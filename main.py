#!/usr/bin/env python3

import argparse

from collections import Counter
from pathlib import Path

_repo_root = Path.cwd() # note: is cwd of dir in which script is executed, not exists.
_in_file = _repo_root / "in_data" / "day1"

def gen_reader(f):
    try:
        with open(f, "r") as g:
            yield from g
    except FileNotFoundError:
        print(f"Error: '{f}' not found")
    except PermissionError:
        print("Permission Error")

def one_first_part():
    # find top 3 most common IDs, multiply them
    tally = Counter()
    for line in gen_reader(_in_file):
        if not line.isspace():
            tally[line.strip()] += 1
    top3 = tally.most_common(3)
    #print(f"Top 3: {top3}")

    to_multiply = [int(x[0]) for x in top3]
    return to_multiply[0] * to_multiply[1] * to_multiply[2]

def one_second_part():
    # find 3 least common IDs, multiply them
    tally = Counter()
    for line in gen_reader(_in_file):
        if not line.isspace():
            tally[line.strip()] += 1
    last3 = [tally.most_common()[-1], tally.most_common()[-2], tally.most_common()[-3]]
    to_multiply = [int(x[0]) for x in last3]
    return to_multiply[0] * to_multiply[1] * to_multiply[2]

def controller():
    parser = argparse.ArgumentParser()
    parser.add_argument("day", help="The day number. e.g. 'one' or 'two'")
    parser.add_argument("-s", "--second-part", help="Switch second part", action="store_true", default=False)

    days = {
        "one": [one_first_part, one_second_part],
        }

    args = parser.parse_args()

    try:
        day = days[args.day]
    except KeyError:
        print(f"Day {args.day} not figured yet")
        return

    if args.second_part:
        if len(day) > 1:
            print(f"Day {args.day} part 2 answer:\n{day[1]()}")
        else:
            print(f"Day {args.day} part 2 not figured yet")
            return
    else:
        print(f"Day {args.day} part 1 answer:\n{day[0]()}")

if __name__ == "__main__":
    controller()

