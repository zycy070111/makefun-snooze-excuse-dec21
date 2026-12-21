"""One-line excuse for hitting snooze.

Why it lands: it treats the alarm like a relationship in crisis, so asking
for five more minutes sounds like a custody negotiation rather than laziness.
The final phrase, "custody of consciousness", gives the joke a crisp payoff.
"""

import os
from pathlib import Path

LINE = (
    "Sorry, my alarm and I are in a trial separation — give me five more "
    "minutes and I might win back custody of consciousness."
)
MAX_CHARS = 200


def emit() -> None:
    assert LINE, "line must not be empty"
    assert LINE == LINE.strip(), "line must not be padded"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert len(LINE) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    emit()
