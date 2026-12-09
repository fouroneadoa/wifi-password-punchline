"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = (
    "Our Wi-Fi password is on a sticky note under the router \u2014 "
    "47 neighbours stream nightly, and the only one locked out is "
    "Dad, who pays for it."
)


def output_dir():
    """Grader mount first, legacy fallback second."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")


def check_length(text):
    """Gate: entry must be 1-140 characters."""
    n = len(text)
    if n < 1 or n > 140:
        raise ValueError("entry is %d characters, must be 1-140" % n)
    return n


def check_content(text):
    """Gate: entry must not be only whitespace and must round-trip UTF-8."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")
    return len(text.encode("utf-8"))


def write_entry():
    """Write the entry text to entry.txt in the output directory."""
    check_length(ENTRY)
    check_content(ENTRY)
    out = output_dir()
    if not out:
        raise RuntimeError("no output directory: set MAKEFUN_OUTPUT_DIR")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
