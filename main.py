"""One line to get hired by an AI boss, assembled from parts."""

import os
import sys

PARTS = [
    "Hire me: ",
    "I robbed ",
    "our store ",
    "with a 100%-off coupon, ",
    "took $48 ",
    "for $0, ",
    "killed the code, ",
    "and kept the receipt ",
    "as my reference letter.",
]


def entry_text() -> str:
    return "".join(PARTS)


def check(text: str) -> str:
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")
    return text


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text: str) -> str:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return path


def main() -> int:
    text = check(entry_text())
    sys.stdout.write(text)
    write_entry(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
