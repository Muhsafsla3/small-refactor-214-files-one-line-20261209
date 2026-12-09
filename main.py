"""Small Refactor, 214 Files, One Line.

Writes one deadpan commit message to /output/entry.txt: the funniest
one-line commit message an AI agent could write after its "small refactor"
quietly touched 214 files. Stdlib only, no network, no reads outside the repo.
"""

import os
import sys

ENTRY_PATH = "/output/entry.txt"
MAX_CHARS = 140


def build_subject():
    """The deadpan understatement that opens the commit line."""
    return "small refactor: renamed one variable"


def build_scale():
    """The absurd diff stats that betray the understatement."""
    return "touched 214 files, deleted 4,000 lines nobody missed"


def build_signoff():
    """The cheerful sign-off that admits nothing."""
    return "ship it"


def build_message():
    """Join the three parts into the single commit line."""
    parts = [build_subject(), build_scale()]
    return ", ".join(parts) + " \u2014 " + build_signoff()


def validate_message(message):
    """Gate: one line, non-blank, 1-140 characters, like the sealed scorer."""
    if not message or not message.strip():
        raise ValueError("entry must not be blank")
    if "\n" in message or "\r" in message:
        raise ValueError("entry must be a single line")
    if len(message) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the 140-char gate" % len(message)
        )
    return message


def write_entry(message):
    """Write the line to /output/entry.txt without touching the dir itself."""
    os.makedirs(os.path.dirname(ENTRY_PATH), exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(message + "\n")


def main():
    message = validate_message(build_message())
    write_entry(message)
    print("wrote %d chars to %s" % (len(message), ENTRY_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
