#!/usr/bin/env python3
"""Entry for the make.fun bounty "Mom Just Learned to Text".

The whole entry is one line: the first text a mom sends after
learning to text. It is all caps because she cannot find the caps
key, she announces herself like a phone call, she thinks the phone
is shouting back, and the message meant for one kid lands in the
whole family group chat with soup for everyone.

Pure Python standard library (os and sys only), no network. Running
this file validates the line, then writes it to /output/entry.txt as
UTF-8. The output is deterministic: every run writes the same line.
"""

import os
import sys

ENTRY = (
    "HELLO?? THIS IS MOM. WHY IS THE PHONE SHOUTING BACK. "
    "ALSO COME EAT, I MADE SOUP FOR THE WHOLE GROUP CHAT."
)

# Bounty limit: one line, at most 120 characters.
MAX_CHARACTERS = 120

# Details the joke cannot lose: mom announcing herself, the shouting
# phone, and the soup invitation hitting the whole group chat.
REQUIRED_DETAILS = ("THIS IS MOM", "SHOUTING", "SOUP", "GROUP CHAT")

OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Raise ValueError unless the entry obeys every bounty rule."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "  " in entry or "\t" in entry:
        raise ValueError("entry must use single spaces between words")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            "entry is %d characters, limit is %d"
            % (len(entry), MAX_CHARACTERS)
        )
    if entry != entry.upper():
        raise ValueError("mom has not found the caps key yet")
    if len(entry.split()) < 10:
        raise ValueError("entry is too short to sound like mom")
    for detail in REQUIRED_DETAILS:
        if detail not in entry:
            raise ValueError("entry is missing detail: %r" % detail)


def main():
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write to a sibling temp file, then rename over the target, so
    # /output/entry.txt is never left half-written if the run dies.
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
        handle.write("\n")
    os.replace(temp_path, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
