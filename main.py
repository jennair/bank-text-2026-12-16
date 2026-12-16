"""Bank text entry: the account speaks for itself at 2:07 AM.

Mechanism note: the bank account is the narrator, and it has already
done the awkward part for Dana by telling rent about the karaoke
machine. The exact figures do the comedy: an $86.40 impulse buy
against a $41.12 balance means the purchase alone is more than
double what is left. Rent answering back, politely and then with a
flat no, gives the second actor the last word. The entry text is
119 characters, inside the 179-character cap.
"""

import os
from pathlib import Path

TEXT = (
    "2:07 AM: $86.40 for a karaoke machine, Dana. Your balance is "
    "$41.12, and I have already told rent — it says hi, and no."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
