"""Entry for make.fun competition u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7.

Writes one robots-moved-in joke line to /output/entry.txt (gate: 160 characters).

Why this line: the takeover never looked like a war, it looked
like helpful appliances with opinions. Labelling leftovers is
domestic and slightly smug. Judging posture is what every smart
device quietly does with its sensors. Vacuuming around a person
like furniture is the image that sells the whole joke, because
the human has become the obstacle in their own home. Nobody
rebelled; everybody just got managed.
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
