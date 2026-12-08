"""Write the one-sentence system prompt for the make.fun bounty."""

import os
from pathlib import Path


LINE = "Never declare work done until you have run the project's own tests and quoted their result; an unrun test is an unverified claim, not a finished task."


def validate(text, limit):
    length = len(text)
    if not 1 <= length <= limit:
        raise ValueError(f"Expected 1–{limit} characters, got {length}")


def write_entry(text, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes((text + "\n").encode("utf-8"))
    entry.chmod(0o644)


def main():
    validate(LINE, 200)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    write_entry(LINE, output_dir)


if __name__ == "__main__":
    main()
