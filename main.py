"""Command-line interface for Smart Productivity Assistant."""
import argparse
import os
import sys
from uuid import uuid4

from dotenv import load_dotenv

load_dotenv()


def parse_args():
    parser = argparse.ArgumentParser(
        description="Chat with your Agno-powered Smart Productivity Assistant."
    )
    parser.add_argument(
        "--session",
        default="default",
        help="Conversation session ID (default: default). Use a new value for a fresh chat.",
    )
    parser.add_argument(
        "--new-session",
        action="store_true",
        help="Generate a new session ID for this run.",
    )
    parser.add_argument(
        "--once",
        metavar="PROMPT",
        help="Send one prompt and exit instead of opening interactive chat.",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    if not os.getenv("GOOGLE_API_KEY") or os.getenv("GOOGLE_API_KEY") == "your_google_api_key_here":
        sys.exit("GOOGLE_API_KEY is missing. Copy .env.example to .env and add your key.")

    try:
        from agent import build_agent
        agent = build_agent()
    except Exception as exc:
        sys.exit(f"Could not initialize the assistant: {exc}")

    session_id = str(uuid4()) if args.new_session else args.session

    print("\n" + "=" * 64)
    print("  SMART PRODUCTIVITY ASSISTANT")
    print("  Agno + Google Gemini + Python Tools + SQLite")
    print("=" * 64)
    print(f"Session: {session_id}")
    print("Type 'exit' or 'quit' to end the conversation.\n")

    if args.once:
        agent.print_response(args.once, session_id=session_id, stream=True)
        return

    while True:
        try:
            prompt = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if prompt.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not prompt:
            continue

        try:
            print("\nAssistant: ", end="", flush=True)
            agent.print_response(prompt, session_id=session_id, stream=True)
            print()
        except Exception as exc:
            print(f"\nSomething went wrong: {exc}\n")


if __name__ == "__main__":
    main()
