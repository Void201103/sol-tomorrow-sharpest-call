#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry writer.

Writes the final SOL price call to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic: the same bytes on every
run. No input, no network, no clock, no randomness — the text is fixed
in this file.

The call (researched 2026-12-04 ~16:52 WIB, verified against CoinGecko):
SOL $66.54 (+1.2% 24h), BTC $50,626 (-6.5% 24h); SOL's bounce high
$69.34 already faded back to $66.54; 48h low $63.20. The field is
saturated with bounce-to-$69-71 calls, so this entry takes the
differentiated fade stance: sellers defend the $70 shelf while BTC
keeps sliding, and SOL drifts back toward its flush low.
"""

import hashlib
import os
import re

ENTRY = (
    "SOL closes Saturday at $64.80. Its bounce already faded from $69.34 "
    "to $66.54 while BTC slid 6.5% to $50,626, so sellers defend the $70 "
    "shelf and SOL drifts back toward the $63.20 flush low; a close above "
    "$71.50 voids the call."
)


def output_path() -> str:
    """Resolve the grader-provided output directory (pre-created)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    text = ENTRY
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"entry sha256: {digest}")
    print(f"entry chars: {len(text)}")
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry must be 1-300 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Sentence boundaries are ". " followed by a capital letter (a plain
    # split on "." would also split the decimals in $64.80, $69.34...).
    sentences = re.split(r"\.\s+(?=[A-Z])", text.strip())
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"entry must be 1-2 sentences, got {len(sentences)}")
    os.makedirs(os.path.dirname(output_path()), exist_ok=True)
    with open(output_path(), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
