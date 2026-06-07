#!/usr/bin/env python3
"""
Abhinav LinkedIn post automation.

Finds one high-signal piece of news from the Indian food-business ecosystem
(via Claude's server-side web search), analyses it, and produces a ready-to-
publish LinkedIn post kit in Abhinav's voice — three post variations plus a
full visual kit — following prompts/system_prompt.md.

Run:
    export ANTHROPIC_API_KEY=sk-ant-...
    python generate_post.py                # writes posts/YYYY-MM-DD.md
    python generate_post.py --stdout       # also print to console

Requires: anthropic>=0.40
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import anthropic

MODEL = "claude-opus-4-8"
ROOT = Path(__file__).resolve().parent
PROMPT_PATH = ROOT / "prompts" / "system_prompt.md"
OUTPUT_DIR = ROOT / "posts"
IST = ZoneInfo("Asia/Kolkata")

# Server-side web search with dynamic filtering (Opus 4.8 supports this).
WEB_SEARCH_TOOL = {
    "type": "web_search_20260209",
    "name": "web_search",
    "max_uses": 8,
    "user_location": {"type": "approximate", "country": "IN"},
}


def build_user_message(today: dt.date) -> str:
    return (
        f"Today's date is {today:%A, %d %B %Y} (IST).\n\n"
        "Search the last 7 days of Indian food-business news, pick the single "
        "best item per the selection criteria, and produce the full LinkedIn "
        "post kit exactly in the STEP 7 output structure. Use only facts you "
        "verify via web search, and cite the source URL in the NEWS SUMMARY."
    )


def generate(today: dt.date) -> str:
    """Run the agentic web-search loop and return the final Markdown kit."""
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env
    system_prompt = PROMPT_PATH.read_text(encoding="utf-8")

    messages: list[dict] = [{"role": "user", "content": build_user_message(today)}]

    # Server-side tools run a server loop; on max iterations it returns
    # pause_turn. Re-send to resume. Cap continuations to avoid runaways.
    for _ in range(6):
        with client.messages.stream(
            model=MODEL,
            max_tokens=32000,
            thinking={"type": "adaptive"},
            output_config={"effort": "high"},
            system=system_prompt,
            tools=[WEB_SEARCH_TOOL],
            messages=messages,
        ) as stream:
            response = stream.get_final_message()

        if response.stop_reason == "pause_turn":
            messages.append({"role": "assistant", "content": response.content})
            continue
        break

    if response.stop_reason == "refusal":
        raise RuntimeError(f"Model refused: {response.stop_details}")

    text = "\n".join(b.text for b in response.content if b.type == "text").strip()
    if not text:
        raise RuntimeError("Model returned no text output.")
    return text


def write_output(today: dt.date, body: str) -> Path:
    OUTPUT_DIR.mkdir(exist_ok=True)
    out_path = OUTPUT_DIR / f"{today:%Y-%m-%d}.md"
    header = (
        f"<!-- Generated {dt.datetime.now(IST):%Y-%m-%d %H:%M %Z} "
        f"by generate_post.py ({MODEL}) -->\n\n"
        f"# LinkedIn Post Kit — {today:%A, %d %B %Y}\n\n"
    )
    out_path.write_text(header + body + "\n", encoding="utf-8")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Abhinav's daily LinkedIn post kit.")
    parser.add_argument("--stdout", action="store_true", help="Also print the kit to console.")
    args = parser.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ERROR: ANTHROPIC_API_KEY is not set.", file=sys.stderr)
        return 1

    today = dt.datetime.now(IST).date()
    print(f"Generating LinkedIn post kit for {today:%Y-%m-%d} (IST)...", file=sys.stderr)

    body = generate(today)
    out_path = write_output(today, body)
    print(f"Wrote {out_path.relative_to(ROOT)}", file=sys.stderr)

    if args.stdout:
        print(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
