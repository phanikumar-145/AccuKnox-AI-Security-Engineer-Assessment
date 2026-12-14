"""A small offline chatbot demonstrating validation and a mock LLM call.

This is deterministic example code, not a trained language model or policy source.
"""
import argparse
import sys

MAX_QUERY_LENGTH = 1000


def validate_query(query):
    """Return trimmed text or raise a helpful error for invalid input."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Please enter a non-empty question.")
    question = query.strip()
    if len(question) > MAX_QUERY_LENGTH:
        raise ValueError(f"Question must be at most {MAX_QUERY_LENGTH} characters.")
    return question


def build_prompt(question):
    return {
        "system": "Be helpful. Do not invent company policies. This is a mock demo.",
        "user": question,
    }


def mock_llm(prompt):
    """Stand in for a model using transparent, deterministic rules."""
    question = prompt["user"].casefold()
    if "leave" in question or "vacation" in question:
        return ("I cannot see your company's leave policy. Please check the official "
                "policy or contact HR. (Mock response; no LLM was called.)")
    if "hello" in question or "hi" == question:
        return "Hello! I am an offline mock chatbot, not a real language model."
    return ("This is an offline mock response. A real chatbot would send your "
            "question to an LLM; please verify any important information.")


def answer(query):
    prompt = build_prompt(validate_query(query))
    response = mock_llm(prompt)
    if not isinstance(response, str) or not response.strip():
        raise ValueError("The chatbot returned an empty response.")
    return response


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--question", help="Ask one question and exit; omit for interactive mode")
    args = parser.parse_args(argv)
    if args.question is not None:
        try:
            print("Bot:", answer(args.question))
            return 0
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
    print("Offline mock chatbot. Type 'exit' or press Ctrl+D to quit.")
    while True:
        try:
            query = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return 0
        if query.strip().casefold() in {"exit", "quit"}:
            print("Goodbye!")
            return 0
        try:
            print("Bot:", answer(query))
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
