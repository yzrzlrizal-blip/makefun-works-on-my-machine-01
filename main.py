"""Write the one-line excuse to the grader's output directory.

The entry text lives in entry.txt beside this file. Before copying, the
program holds it to the competition gate: UTF-8 text of 1 to 280
characters, not only white space, on a single line. The bytes are then
written atomically (a temp file in the output directory, renamed into
place) so the grader only ever sees the finished entry.txt, identical
on every run.
"""

import os
import sys

MAX_CHARS = 280


def load_entry() -> bytes:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "rb") as source:
        return source.read()


def check_gate(payload: bytes) -> None:
    text = payload.decode("utf-8")  # raises unless the entry is UTF-8
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry.txt is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry.txt is {len(text)} characters, over {MAX_CHARS}")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry.txt must be a single line")


def write_atomic(out_dir: str, payload: bytes) -> None:
    tmp_path = os.path.join(out_dir, "entry-tmp.txt")
    with open(tmp_path, "wb") as target:
        target.write(payload)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))


def main() -> int:
    payload = load_entry()
    check_gate(payload)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_atomic(out_dir, payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
