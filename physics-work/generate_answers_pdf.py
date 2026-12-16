#!/usr/bin/env python3
"""Generate AP Physics 1 Problems 4-1 Work answers PDF using Myfont."""

from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
FONT_PATH = ROOT / "Myfont-Regular.otf"
OUT_PATH = ROOT / "AP_Physics_1_Problems_4-1_Work_Answers.pdf"

# Calligraphr font lacks -, =, /, +, (), and degree. Spell those out.
pdfmetrics.registerFont(TTFont("Myfont", str(FONT_PATH)))

TITLE_SIZE = 22
HEAD_SIZE = 16
BODY_SIZE = 13
LINE = 18
MARGIN_X = 0.75 * inch
MARGIN_TOP = 0.7 * inch
MARGIN_BOTTOM = 0.7 * inch


def wrap_text(text: str, font: str, size: float, max_width: float) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = word if not current else f"{current} {word}"
        if pdfmetrics.stringWidth(trial, font, size) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [""]


def draw_wrapped(c: canvas.Canvas, text: str, x: float, y: float, max_width: float, size: float) -> float:
    for line in wrap_text(text, "Myfont", size, max_width):
        if y < MARGIN_BOTTOM:
            c.showPage()
            c.setFont("Myfont", size)
            y = letter[1] - MARGIN_TOP
        c.setFont("Myfont", size)
        c.drawString(x, y, line)
        y -= LINE
    return y


def main() -> None:
    width, height = letter
    max_width = width - 2 * MARGIN_X
    c = canvas.Canvas(str(OUT_PATH), pagesize=letter)
    y = height - MARGIN_TOP

    c.setFont("Myfont", TITLE_SIZE)
    c.drawString(MARGIN_X, y, "AP Physics 1 Work")
    y -= LINE + 4
    c.setFont("Myfont", HEAD_SIZE)
    c.drawString(MARGIN_X, y, "Problems 4 1 Work Answers")
    y -= LINE
    c.setFont("Myfont", BODY_SIZE)
    c.drawString(MARGIN_X, y, "Using g equals 9.8 meters per second squared.")
    y -= LINE * 1.5

    problems = [
        (
            "1.",
            "0 J",
            "You carry the package horizontally, so the lifting force is vertical and the displacement is horizontal. The angle between force and displacement is 90 degrees. Cosine of 90 degrees is 0, so W equals F d cosine theta equals 0 J.",
        ),
        (
            "2.",
            "531 J",
            "Work to lift at constant speed: W equals F d equals 625 N times 0.85 m equals 531.25 J, which rounds to 531 J.",
        ),
        (
            "3.",
            "702 J",
            "W equals F d cosine theta equals 225 N times 3.50 m times cosine of 27.0 degrees. Cosine of 27.0 degrees is about 0.8910, so W equals 787.5 times 0.8910 equals 702 J.",
        ),
        (
            "4.",
            "344 J",
            "Constant speed means net force is zero. Tension T equals mu sub k m g divided by the quantity cosine theta plus mu sub k sine theta. With m equals 55.5 kg, mu sub k equals 0.330, and theta equals 28.0 degrees, T equals 173 N. Work done by the pull is W equals T d cosine theta equals 173 N times 2.25 m times cosine of 28.0 degrees equals 344 J.",
        ),
        (
            "5a.",
            "1.93 times 10 to the 3 J",
            "W equals m g h equals 68 kg times 9.8 meters per second squared times 2.9 m equals 1933 J, or 1.93 times 10 to the 3 J.",
        ),
        (
            "5b.",
            "840 W",
            "Power P equals W divided by t equals 1933 J divided by 2.3 s equals 840 W.",
        ),
        (
            "6.",
            "127 J",
            "W equals m g h equals 65 kg times 9.8 meters per second squared times 0.2 m equals 127 J.",
        ),
        (
            "7a.",
            "1.64 times 10 to the 8 J",
            "W equals m g h equals 419000 kg times 9.8 meters per second squared times 40 m equals 1.64 times 10 to the 8 J.",
        ),
        (
            "7b.",
            "1.90 times 10 to the 3 W",
            "Time is 24 hours equals 86400 s. Power P equals W divided by t equals 1.64 times 10 to the 8 J divided by 86400 s equals 1.90 times 10 to the 3 W.",
        ),
        (
            "8.",
            "1.47 times 10 to the negative 3 J",
            "Convert units: 15 grams equals 0.015 kg, and 1.0 centimeter equals 0.010 m. W equals m g h equals 0.015 kg times 9.8 meters per second squared times 0.010 m equals 1.47 times 10 to the negative 3 J.",
        ),
        (
            "9a.",
            "7.55 J",
            "Mass is 1100 grams equals 1.10 kg. At constant velocity the applied force equals weight, so W equals m g h equals 1.10 kg times 9.8 meters per second squared times 0.7 m equals 7.55 J.",
        ),
        (
            "9b.",
            "minus 7.55 J",
            "Gravity acts opposite the upward displacement, so W sub g equals minus m g h equals minus 7.55 J.",
        ),
    ]

    for label, answer, explanation in problems:
        block = f"Problem {label} Answer: {answer}. {explanation}"
        y = draw_wrapped(c, block, MARGIN_X, y, max_width, BODY_SIZE)
        y -= LINE * 0.6

    c.save()
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
