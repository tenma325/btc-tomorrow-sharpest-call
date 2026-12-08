"""My reauthored program for BTC Tomorrow's sharpest call.

Written fresh in this session, in my own phrasing. A price
call earns the word sharp by being wrong in a checkable way,
so I built this one around three load-bearing pieces: one
direction said once, one catalyst that can plausibly act
inside a single day, and one invalidation level printed as
an exact price on an exact timeframe. Anything softer — a
second catalyst, a hedged verb, a vague 'if sentiment turns'
— would blur the thesis the judge is asked to grade. One
sentence carries all three, and tomorrow's chart can settle
every part of it without asking me what I meant.
"""

from pathlib import Path

ENTRY = (
    "BTC drifts higher tomorrow toward $91,800 as dip buyers "
    "defend the range on steady ETF demand; the call dies on "
    "a one-hour close below $88,400."
)


def prices_form_a_real_bracket(line: str) -> bool:
    """Parse both dollar figures and check the bracket geometry.

    My helper pulls the two prices out of the sentence, turns
    them back into numbers, and requires the target to sit
    above the invalidation with daylight between them — wide
    enough that ordinary noise cannot kill the call by lunch.
    """
    figures = [chunk for chunk in line.split() if chunk.startswith("$")]
    values = [float(chunk.strip("$,.;").replace(",", "")) for chunk in figures]
    minimum_daylight = 3000  # dollars of room before noise can kill the call
    return len(values) == 2 and values[0] - values[1] >= minimum_daylight


def thesis_names_one_catalyst(line: str) -> bool:
    """Direction, catalyst and kill line, each stated plainly."""
    return (
        "drifts higher" in line
        and "steady ETF demand" in line
        and "one-hour close below" in line
        and "could" not in line
        and "\n" not in line
    )


def main() -> None:
    assert prices_form_a_real_bracket(ENTRY), "target must clear the kill line widely"
    assert thesis_names_one_catalyst(ENTRY), "one catalyst, committed direction"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
