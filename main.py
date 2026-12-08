#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention — MakeFun entry.

Writes a compact, repeatable formula for AI Shorts (1-280 chars) to
/output/entry.txt: the hook template, the caption system and the
retention beats that hold a viewer from the first second to the last.

Chosen formula (see CANDIDATES.md for the candidates and the rationale):
    "HOOK (0-1s): 'Stop doing X — do THIS instead' over the end-result
    visual first. CAPTIONS: 3-5 words per line, keyword highlighted,
    synced to speech. RETENTION: new pattern every 2s, open loop at
    40%, payoff at 90%, last frame loops into the first."
"""

import os
import sys

LINE = "HOOK (0-1s): 'Stop doing X — do THIS instead' over the end-result visual first. CAPTIONS: 3-5 words per line, keyword highlighted, synced to speech. RETENTION: new pattern every 2s, open loop at 40%, payoff at 90%, last frame loops into the first."
MAX_CHARS = 280


def main() -> int:
    # Gate self-check: 1-280 UTF-8 chars, not only whitespace.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is only whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the chosen formula — within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written line is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
