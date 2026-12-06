#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to <output_dir>/entry.txt (output dir from MAKEFUN_OUTPUT_DIR or /output).

Gate (per RULES.txt): the file must be UTF-8 text of 1 to 180 characters,
not only whitespace, a single line. Violations exit 1 before writing.
"""

import os
import sys

MAX_CHARS = 180

PREDICTION = (
    "By 31 December 2027, Bitcoin closes above $250,000, with AI agents "
    "placing most daily BTC trades \u2014 and the year's biggest single BTC "
    "transfer is signed by an agent, not a person."
)


def main() -> int:
    text = PREDICTION

    # Gate: non-empty, not only whitespace.
    if not text or not text.strip():
        print("gate failed: prediction is empty or only whitespace",
              file=sys.stderr)
        return 1

    # Gate: single line (no newline characters inside the text).
    if "\n" in text or "\r" in text:
        print("gate failed: prediction must be a single line",
              file=sys.stderr)
        return 1

    # Gate: 1 to 180 characters.
    n = len(text)
    if n < 1 or n > MAX_CHARS:
        print(f"gate failed: {n} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1

    # Gate: encodable as UTF-8.
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"gate failed: not UTF-8 encodable: {exc}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Write atomically via a temp file in the same directory, then verify
    # by reading back: a failed or partial write must never leave a bad
    # entry.txt behind, and the file on disk must be exactly the gated text.
    import tempfile

    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-",
                                    suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data + b"\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(out_path, 0o644)

    with open(out_path, "rb") as fh:
        if fh.read() != data + b"\n":
            print("gate failed: written file does not match prediction",
                  file=sys.stderr)
            return 1

    print(f"wrote {out_path} ({n} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
