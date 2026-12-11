"""It Works on My Machine: One Line Excuse.

Writes a single line (max 200 characters) to /output/entry.txt.
The line: the excuse right after "it works on my machine" — this laptop
is the only one on Earth with the undocumented env var from March, a
cache from the demo, and the client double-clicking at 3 a.m.
"""

import os

LINE = (
    "It works on my machine \u2014 mine\u2019s the only laptop with the "
    "undocumented env var from March, a cache from the demo, and the "
    "client double-clicking at 3 a.m."
)


def main() -> None:
    # Fail loudly rather than writing an entry the gate would refuse:
    # the gate requires UTF-8 text of 1 to 200 characters, not only
    # whitespace, and one line means one line — an embedded newline or
    # carriage return would make the file fail the gate's line check.
    if (
        len(LINE) < 1
        or len(LINE) > 200
        or not LINE.strip()
        or "\n" in LINE
        or "\r" in LINE
    ):
        raise ValueError(
            f"Line is {len(LINE)} characters; gate requires 1-200, single line."
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
