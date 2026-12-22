"""Christmas Tree Complaint entry: one line from the tree itself.

Writes the final line verbatim to ``entry.txt`` under ``$OUTPUT_DIR``
(default ``/output``). Fixed string, no inputs, no trailing newline.
"""

import os
from pathlib import Path

ENTRY = 'All night I held your star, your lights, and a secret engagement ring hidden in my branches, and this morning you thanked Santa.'


def main():
    # OUTPUT_DIR lets local runs redirect output; judging uses /output.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
