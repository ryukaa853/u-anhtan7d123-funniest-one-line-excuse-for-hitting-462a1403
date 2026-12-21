"""Funniest One-Line Excuse for Hitting Snooze — entry program.

Drafted angles considered: a dream promotion, buffering, a comfortable
position worth studying, sleep finally showing up, and blaming the
optimist who set the alarm. The last won: it bargains directly with
the alarm, shifts the blame to last-night me, and lands on a plain,
honest refusal instead of a forced pun. Every word earns its place:
the plea, the culprit, and the verdict.

Writes exactly one sentence to /output/entry.txt. Outside the
grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

LINE = (
    "Alarm, five more minutes, please — last-night me set you in a "
    "fit of optimism, and I refuse to be punished for his beliefs."
)


def validate(line: str) -> None:
    """Gate: UTF-8 text of 1-200 characters, not only white space.

    Also guards the brief: one line, one sentence, plainly asking
    the alarm for five more minutes of sleep.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be blank or whitespace-only")
    if any(c in line for c in "\n\r\t"):
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if "five more minutes" not in line:
        raise ValueError("entry must ask for five more minutes")
    if not line.startswith("Alarm,"):
        raise ValueError("entry must bargain with the alarm directly")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
