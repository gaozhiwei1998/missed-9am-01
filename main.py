"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 120 characters).

Believable because it is barely an excuse: the calendar-body split is universal, and 'my body had the password' gives the veto a mechanism. Short enough to actually send, honest enough to get a laugh instead of a warning.
"""
import os

LINE = "Sorry I missed the 9 a.m. call - my calendar said 9, my body said absolutely not, and my body had the password."
# Gate from the competition rules: entry.txt, 1-120 characters, UTF-8.
GATE = 120


def write_entry(line, out_dir):
    """Validate the excuse against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 120-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
