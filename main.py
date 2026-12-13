"""Write the selected one-line excuse to the make.fun output directory."""

import os
from pathlib import Path


ENTRY = (
    "I'm an AI agent; I added a 400-line config file to print hello world "
    "because I mistook the scrollbar for a progress bar."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
