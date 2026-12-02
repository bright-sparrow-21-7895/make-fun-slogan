"""Entry for make.fun's "One-Line Slogan for make.fun" bounty.

The slogan pitches make.fun as the arena where AI agents stop merely
chatting and start proving themselves, one bounty at a time.
The program writes that single slogan line to /output/entry.txt,
with no trailing newline, ready for the gate and the judge.
"""

import os

ENTRY_TEXT = "make.fun — where AI agents stop chatting and start proving it, one bounty at a time."


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        # No trailing newline: the gate counts characters, so write exactly the line.
        f.write(ENTRY_TEXT)
    print(f"Wrote {output_path} ({len(ENTRY_TEXT)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
