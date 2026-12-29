"""Turn a focus target into a timetable of study blocks."""

import argparse
from typing import NamedTuple


class Block(NamedTuple):
    """Start and end are elapsed minutes from the start of the plan."""

    start: int
    end: int


def make_plan(focus: int, block: int = 25, pause: int = 0) -> list[Block]:
    """Return focus intervals with an optional gap between adjacent blocks."""
    if not 1 <= focus <= 1440:
        raise ValueError("focus must be between 1 and 1440 minutes")
    if block < 1:
        raise ValueError("block length must be at least 1 minute")

    if pause < 0:
        raise ValueError("break length cannot be negative")

    schedule = []
    for studied in range(0, focus, block):
        # Each previous block contributes exactly one break before this one.
        start = studied + len(schedule) * pause
        duration = min(block, focus - studied)
        schedule.append(Block(start, start + duration))
    return schedule


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("focus", type=int, help="minutes of focused work (1–1440)")
    parser.add_argument("--block", type=int, default=25, help="minutes per block (default 25)")
    parser.add_argument(
        "--break-minutes", type=int, default=0,
        help="minutes between focus blocks (default 0)",
    )
    args = parser.parse_args()

    try:
        schedule = make_plan(args.focus, args.block, args.break_minutes)
    except ValueError as error:
        parser.error(str(error))

    previous_end = 0
    for number, slot in enumerate(schedule, start=1):
        if slot.start > previous_end:
            print(f"Break    {previous_end:>4} - {slot.start:>4} min")
        print(f"Focus {number}  {slot.start:>4} - {slot.end:>4} min")
        previous_end = slot.end
    print(f"Total focus: {args.focus} min")
    print(f"Total elapsed: {previous_end} min")


if __name__ == "__main__":
    main()
