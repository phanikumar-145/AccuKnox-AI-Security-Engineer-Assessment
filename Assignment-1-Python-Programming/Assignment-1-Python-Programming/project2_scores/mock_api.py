"""Local sample HTTP API. Only binds to localhost; intended for testing."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

DATA = Path(__file__).with_name("sample_api_data.json")
ENDPOINT = "/scores"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != ENDPOINT:
            self.send_error(404, "Endpoint not found")
            return
        try:
            body = json.dumps(json.loads(DATA.read_text(encoding="utf-8"))).encode("utf-8")
        except (OSError, ValueError):
            self.send_error(500, "Sample data unavailable")
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the local sample API")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    with HTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Serving http://127.0.0.1:{args.port}{ENDPOINT}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
