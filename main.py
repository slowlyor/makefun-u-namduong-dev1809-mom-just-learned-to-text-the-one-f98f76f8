#!/usr/bin/env python3
"""Write one mom-text one-liner to /output/entry.txt.

The joke stacks three first-text tells in a single breath: the phone
is stuck shouting in caps, the message is a secret meant for one kid
landing where everyone can read it, and mom signs off like a letter.
"""

import os

# Final line, kept under the 120-character gate. The revision trades
# the greeting for the freezer detail and drops an article, so the
# caps, the leaked secret, and the letter-style sign-off all land.
LINE = (
    "HI ITS MOM WHY IS PHONE SHOUTING. DONT TELL YOUR BROTHER HIS "
    "BIRTHDAY MONEY IS IN THE FREEZER BEHIND THE PEAS. LOVE MOM"
)


def main() -> None:
    """Write the single entry line, creating /output if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
