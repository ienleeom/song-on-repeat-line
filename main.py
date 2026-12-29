import os
from pathlib import Path

ENTRY = "'As It Was' — 2:47 of it, 214 replays since Tuesday, and I still wait for the 'answer the phone' line like it might ring for me."


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
