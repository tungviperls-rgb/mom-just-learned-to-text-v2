"""Write the one-line entry for 'Mom Just Learned to Text: The One-Liner'.

The line is a live text, not a report about one: Mom invites her kid to
Sunday dinner, the phone turns her soup into soap, she corrects herself
in all caps, and Dad has already eaten a bowl of it.
"""

import os
from pathlib import Path

LINE = (
    "Sunday dinner, I'm making your favorite soap. SOUP. "
    "Too late, your father already finished a bowl."
)


def output_path() -> Path:
    # The harness reads /output/entry.txt; fall back to a local folder
    # only when /output is not writable (e.g. a plain local run).
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        if os.access(target.parent, os.W_OK):
            return target
    except OSError:
        pass
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    return local


def main() -> None:
    path = output_path()
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)} bytes={len(LINE.encode('utf-8'))} gate=120")
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
