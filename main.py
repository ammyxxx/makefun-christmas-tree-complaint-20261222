import os
from pathlib import Path

ENTRY = 'All night I held your star, your lights, and a secret engagement ring hidden in my branches, and this morning you thanked Santa.'


def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
