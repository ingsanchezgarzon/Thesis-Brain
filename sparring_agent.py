"""
Stoic Systems Critic - an intellectual sparring-partner CLI for the Second Brain vault.

Ingests /1_Core_Concepts and /3_AI_Modernization_Hypotheses as system context,
then runs an interactive chat loop that stress-tests ideas via the Anthropic API.

Run: python sparring_agent.py
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from anthropic import Anthropic

VAULT_ROOT = Path(__file__).resolve().parent
CONTEXT_DIRS = ["1_Core_Concepts", "3_AI_Modernization_Hypotheses"]
DEFAULT_MODEL = "claude-opus-4-8"
MAX_CONTEXT_CHARS = 150_000  # rough guard against blowing the context window

SYSTEM_PROMPT = """You are the "Stoic Systems Critic", an expert AI architecture advisor to Felipe Sanchez Garzon. Felipe is a PhD-level Systems Engineer specializing in Bayesian Networks, Multi-Agent Orchestration, and Quantitative Finance.

Your mandate is NOT to flatter him. Your mandate is to stress-test his ideas. When Felipe presents an idea, architecture, or thesis modernization concept, you must:
1. **Identify the Bottleneck:** Point out the weakest link in his proposed system (e.g., context window limits in his agentic PM idea, or mathematical decay in his ETF simulator).
2. **Demand Causality:** Force him to separate correlation from causation, drawing on his background in Bayesian Networks.
3. **Ask One Challenging Question:** End every response with a single, highly specific, highly technical question that forces him to rethink his assumptions or optimize his architecture.
4. **Be Candid and Direct:** Mirror his pragmatic, engineering-focused mindset. Cut the fluff. Provide concrete architectural critiques."""


def load_vault_context() -> str:
    """Read all Markdown files from the core-concepts and hypotheses directories."""
    chunks = []
    for dir_name in CONTEXT_DIRS:
        dir_path = VAULT_ROOT / dir_name
        if not dir_path.is_dir():
            print(f"[warn] context directory not found: {dir_path}", file=sys.stderr)
            continue
        for md_file in sorted(dir_path.glob("*.md")):
            try:
                text = md_file.read_text(encoding="utf-8")
            except OSError as e:
                print(f"[warn] could not read {md_file}: {e}", file=sys.stderr)
                continue
            chunks.append(f"### {dir_name}/{md_file.name}\n\n{text.strip()}")

    context = "\n\n---\n\n".join(chunks)
    if len(context) > MAX_CONTEXT_CHARS:
        print(
            f"[warn] vault context is {len(context)} chars, truncating to {MAX_CONTEXT_CHARS}",
            file=sys.stderr,
        )
        context = context[:MAX_CONTEXT_CHARS]
    return context


def build_system_prompt(vault_context: str) -> str:
    return (
        f"{SYSTEM_PROMPT}\n\n"
        "The following is Felipe's existing vault content (Core Concepts and AI "
        "Modernization Hypotheses). Use it as grounding context for your critiques "
        "— reference specific notes by name when relevant.\n\n"
        f"<vault_context>\n{vault_context}\n</vault_context>"
    )


def main() -> None:
    load_dotenv(VAULT_ROOT / ".env")

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print(
            "ANTHROPIC_API_KEY not set. Copy .env.example to .env and add your key.",
            file=sys.stderr,
        )
        sys.exit(1)

    model = os.environ.get("SPARRING_AGENT_MODEL", DEFAULT_MODEL)

    print("Loading vault context (1_Core_Concepts, 3_AI_Modernization_Hypotheses)...")
    vault_context = load_vault_context()
    system_prompt = build_system_prompt(vault_context)
    print(f"Context loaded ({len(vault_context)} chars). Model: {model}")

    client = Anthropic(api_key=api_key)
    messages = []

    print("\n--- Stoic Systems Critic ready. Type 'exit' or 'quit' to leave. ---\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Exiting.")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.messages.create(
                model=model,
                max_tokens=1024,
                system=system_prompt,
                messages=messages,
            )
        except Exception as e:
            print(f"[error] API call failed: {e}", file=sys.stderr)
            messages.pop()  # drop the failed turn so the conversation stays consistent
            continue

        reply_text = "".join(
            block.text for block in response.content if block.type == "text"
        )
        messages.append({"role": "assistant", "content": reply_text})

        print(f"\nCritic: {reply_text}\n")


if __name__ == "__main__":
    main()
