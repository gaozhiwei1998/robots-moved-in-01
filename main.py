"""Entry for make.fun competition u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.

Writes one robots-moved-in joke line to /output/entry.txt (gate: 160 characters).
"""
import os

LINE = "The robots did not take over; they just started labelling my leftovers, judging my posture, and vacuuming around me like I am furniture."


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if len(text) > 160:
        raise ValueError("entry line is over the 160-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
