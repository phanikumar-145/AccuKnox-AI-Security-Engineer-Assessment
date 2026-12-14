from contextlib import closing
import csv
import importlib.util
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import HTTPServer

ROOT = Path(__file__).resolve().parents[1]

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class AssignmentTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)

    def start_api(self, folder):
        mod = load(folder + '_server', ROOT / folder / 'mock_api.py')
        server = HTTPServer(('127.0.0.1', 0), mod.Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        def stop():
            server.shutdown()
            server.server_close()
            thread.join()
        self.addCleanup(stop)
        return f'http://127.0.0.1:{server.server_port}{mod.ENDPOINT}'

    def run_app(self, folder, *args):
        return subprocess.run([sys.executable, str(ROOT / folder / 'app.py'), *map(str, args)], text=True, capture_output=True, timeout=30)

    def test_books_http_cli_and_idempotency(self):
        url = self.start_api('project1_books')
        db = self.path / 'books.db'
        for _ in range(2):
            result = self.run_app('project1_books', '--url', url, '--db', db)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('The Hobbit | J. R. R. Tolkien | 1937', result.stdout)
            self.assertIn('Total records: 3', result.stdout)
        with closing(sqlite3.connect(db)) as conn, conn:
            self.assertEqual(conn.execute('SELECT count(*) FROM books').fetchone()[0], 3)
        failure = self.run_app('project1_books', '--url', url + '/bad', '--db', db)
        self.assertNotEqual(failure.returncode, 0)
        self.assertIn('Error:', failure.stderr)

    def test_scores_http_database_and_chart(self):
        url = self.start_api('project2_scores')
        db, chart = self.path / 'scores.db', self.path / 'chart.png'
        result = self.run_app('project2_scores', '--url', url, '--db', db, '--chart', chart)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Meera | 95.00', result.stdout)
        self.assertEqual(chart.read_bytes()[:8], b'\x89PNG\r\n\x1a\n')
        with closing(sqlite3.connect(db)) as conn, conn:
            self.assertEqual(conn.execute('SELECT average FROM student_averages WHERE name=?', ('Ravi',)).fetchone()[0], 75)

    def test_users_csv_cli_and_invalid_input(self):
        folder = 'project3_users'
        db = self.path / 'users.db'
        data = ROOT / folder / 'sample_users.csv'
        result = self.run_app(folder, '--csv', data, '--db', db)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Total records: 3', result.stdout)
        bad = self.path / 'bad.csv'
        bad.write_text('id,name,email\n4,New,new@example.com\n5,Bad,not-an-email\n', encoding='utf-8')
        result = self.run_app(folder, '--csv', bad, '--db', db)
        self.assertNotEqual(result.returncode, 0)
        with closing(sqlite3.connect(db)) as conn, conn:
            self.assertEqual(conn.execute('SELECT count(*) FROM users').fetchone()[0], 3)

    def test_users_database_conflict_rolls_back(self):
        module = load('users_app', ROOT / 'project3_users' / 'app.py')
        db = self.path / 'users.db'
        module.save_users(db, [(1, 'Original', 'original@example.com'), (2, 'Other', 'other@example.com')])
        with self.assertRaises(sqlite3.IntegrityError):
            module.save_users(db, [(1, 'Changed', 'changed@example.com'), (3, 'Collision', 'other@example.com')])
        with closing(sqlite3.connect(db)) as conn, conn:
            self.assertEqual(conn.execute('SELECT name FROM users WHERE id=1').fetchone()[0], 'Original')

    def test_scores_invalid_input_preserves_snapshot(self):
        module = load('scores_app', ROOT / 'project2_scores' / 'app.py')
        db = self.path / 'scores.db'
        module.save_averages(db, [('Original', 80)])
        with self.assertRaises(sqlite3.IntegrityError):
            module.save_averages(db, [('New', 50), ('Bad', 101)])
        with closing(sqlite3.connect(db)) as conn, conn:
            self.assertEqual(conn.execute('SELECT name, average FROM student_averages').fetchall(), [('Original', 80)])

if __name__ == '__main__':
    unittest.main()
