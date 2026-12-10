"""Entry: Your Session Has Expired — the one-line version that hurts.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python standard library only.
"""

import os

SENTENCE = "Your session has expired. Log in again to lose the work you already finished. Again."


def main() -> None:
    # Gate: 1-199 characters, one line, not only whitespace.
    assert 1 <= len(SENTENCE) <= 199, f"length {len(SENTENCE)} out of range"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "must be one line"
    assert SENTENCE.strip(), "must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")

    # Post-write verification: the file must hold exactly the sentence.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == SENTENCE + "\n", "written file differs from sentence"
    assert 1 <= len(written.rstrip("\n")) <= 199, "written line out of range"


if __name__ == "__main__":
    main()
