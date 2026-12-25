"""One line to get hired by an AI boss, assembled from parts."""

import os
import sys

PARTS = [
    "Hire me: ",
    "six minutes ",
    "after my deploy, ",
    "customers ",
    "still saw ",
    "the old site. ",
    "Uploaded ",
    "is not live.",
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
