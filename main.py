"""Smoke Detector Restaurant Review — make.fun entry.

Judge order: one-line restaurant review in the smoke detector's voice,
fast laugh, vivid kitchen scene, relatable, crisp. Object-voice rule:
owner's specific guilty act plus one counted object, accusation in the
review genre, sting last, never narrate or explain. The ceiling places
the detector in clause one; Mili on kitchen duty is the evidence.
"""
import os


def get_line():
    # Revision: verdict and detector's ceiling vantage in the first
    # five words, so the review voice lands before the scene does.
    review = "One star from the ceiling: bacon unattended, "
    scene = "Mili — 4.5 kilos of Teddy — on kitchen duty, owner in the shower; "
    sting = "I screamed, dinner still tasted of tire fire."
    return review + scene + sting


def main():
    line = get_line()
    assert 1 <= len(line) <= 180, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
