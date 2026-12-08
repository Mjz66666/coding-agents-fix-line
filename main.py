import os
from pathlib import Path


LINE = "Never declare work done until you have run the project's own tests and quoted their result; an unrun test is an unverified claim, not a finished task."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"Expected 1–200 characters, got {len(LINE)}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    os.makedirs(output_dir, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_bytes((LINE + "\n").encode("utf-8"))
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
