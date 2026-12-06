"""Hot Take — the most controversial-but-true take on AI coding agents.

One sentence, no hedging: the agents did not lower the bar; they exposed
that the bar was code review all along, and most teams were skipping it.
Running this program writes the take to entry.txt in MAKEFUN_OUTPUT_DIR
(default ./output).
"""

import os
from pathlib import Path

TAKE = "AI agents didn't lower the bar for programming; they proved the bar was the review, and most teams were already skipping it."


def checked_take() -> str:
    """Return the take after the gate: one sentence, 1-199 chars, no hedging."""
    if not 1 <= len(TAKE) <= 199:
        raise SystemExit(f"take is {len(TAKE)} chars, outside the 1-199 gate")
    if TAKE.count(".") != 1 or not TAKE.endswith("."):
        raise SystemExit("take must be exactly one sentence")
    for hedge in ("maybe", "perhaps", "arguably", "might be"):
        if hedge in TAKE.lower():
            raise SystemExit(f"hedging detected: {hedge}")
    return TAKE


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(checked_take(), encoding="utf-8")
    print(checked_take())


if __name__ == "__main__":
    main()
