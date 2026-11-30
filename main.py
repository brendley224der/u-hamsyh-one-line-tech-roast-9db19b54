"""One-Line Tech Roast entry.

Writes a single roast line to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when run locally). Pure Python standard library, fully deterministic.
"""

import os
from pathlib import Path

ROAST = "Our chatbot passed the Turing test — it now confidently hallucinates its own performance reviews."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ROAST.strip()
    assert 1 <= len(text) <= 160, f"roast is {len(text)} chars, must be 1-160"
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
