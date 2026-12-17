"""Last Cookie Excuse entry.

Writes one funny excuse line (at most 120 characters) for eating the
last Christmas cookie to /output/entry.txt, as the bounty requires.
The text is fixed so repeated runs write identical bytes.
MAKEFUN_OUTPUT_DIR can stand in for /output when testing locally.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Final line, revised from the lonely-cookie draft: a concrete
# gingerbread man who can actually break eye contact, an explicit
# excuse ("so I ate him"), and the payoff held to the last words.
TEXT = (
    "The gingerbread man broke eye contact first, so I ate him "
    "before it turned into a hostage situation."
)


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
