#!/usr/bin/env python3
"""Entry for make.fun bounty: Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one compact, repeatable formula for AI Shorts — the hook lock
(first two seconds), the caption system, the retention beat map and the
tool chain, applied beat by beat to the example Short "I Let My AI Farm
a Testnet While I Slept" — to /output/entry.txt (with a local fallback
to output/entry.txt).
"""

import os

# The formula, in its four locks. Each part is written the way it is
# spoken about in the README: hook, captions, retention, tool chain.
HOOK = (
    "HOOK 0-2s: blurred bal.; 'My AI farmed overnight: one failed'; "
    "loop=which."
)
CAPTIONS = "CAPS: word-by-word Anton lower 3rd; yellow numbers/$=attn."
RETENTION = (
    "RET: rehook/7s;0-3 alarm/balance up;3-15 log @2,3:30,5;15-23 fail;"
    "23-30 reveal+next Q; end=start."
)
TOOLS = "TOOLS: Gen-4 9:16, ElevenLabs Adam 1.05, CapCut"

ENTRY = " ".join((HOOK, CAPTIONS, RETENTION, TOOLS))

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> bool:
    """Gate: UTF-8 text of 1-280 characters, not only whitespace,
    exactly one line."""
    if not isinstance(text, str):
        return False
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    return "\n" not in text and "\r" not in text


def main() -> None:
    if not validate(ENTRY):
        raise SystemExit("entry failed validation")
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
