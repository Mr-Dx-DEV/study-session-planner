"""Turn a focus target into a timetable of study blocks."""

import argparse
from typing import NamedTuple


class Block(NamedTuple):
    """Start and end are elapsed minutes from the start of the plan."""

    start: int
    end: int


def make_plan(focus: int, block: int = 25) -> list[Block]:
    """Split the focus target, keeping a shorter final block if needed."""
    if not 1 <= focus <= 1440:
        raise ValueError("focus must be between 1 and 1440 minutes")
    if block < 1:
        raise ValueError("block length must be at least 1 minute")

    return [
        Block(start, min(start + block, focus))
        for start in range(0, focus, block)
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("focus", type=int, help="minutes of focused work (1–1440)")
    parser.add_argument("--block", type=int, default=25, help="minutes per block (default 25)")
    args = parser.parse_args()

    try:
        schedule = make_plan(args.focus, args.block)
    except ValueError as error:
        parser.error(str(error))

    for number, slot in enumerate(schedule, start=1):
        print(f"Focus {number}  {slot.start:>4} - {slot.end:>4} min")
    print(f"Total focus: {args.focus} min")


if __name__ == "__main__":
    main()
