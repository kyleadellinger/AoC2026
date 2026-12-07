#!/usr/bin/env python3

import argparse

from itertools import cycle
from collections import Counter
from pathlib import Path

_repo_root = Path.cwd() # note: is cwd of dir in which script is executed, not exists.
_day1_file = _repo_root / "in_data" / "day1"
_day2_file = _repo_root / "in_data" / "day2"

def gen_reader(f):
    try:
        with open(f, "r") as g:
            yield from g
    except FileNotFoundError:
        print(f"Error: '{f}' not found")
    except PermissionError:
        print("Permission Error")

def gen_gen(x):
    yield from x

def one_first_part():
    """find top 3 most common IDs, multiply them"""
    tally = Counter()
    for line in gen_reader(_day1_file):
        if not line.isspace():
            tally[line.strip()] += 1
    top3 = tally.most_common(3)
    #print(f"Top 3: {top3}")

    to_multiply = [int(x[0]) for x in top3]
    return to_multiply[0] * to_multiply[1] * to_multiply[2]

def one_second_part():
    """find 3 least common IDs, multiply them"""
    tally = Counter()
    for line in gen_reader(_day1_file):
        if not line.isspace():
            tally[line.strip()] += 1
    last3 = [tally.most_common()[-1], tally.most_common()[-2], tally.most_common()[-3]]
    to_multiply = [int(x[0]) for x in last3]
    return to_multiply[0] * to_multiply[1] * to_multiply[2]

def two_first_part(example_seq: str = None):
    """
    'roygbv'
    find distance traveled
    not 2665 (low)
    not 3685 (low)

    >>> two_first_part(example_seq = 'obbvb')
    16

    >>> two_first_part(example_seq = 'roygbv')
    11

    >>> two_first_part(example_seq = 'vbgyor')
    30

    >>> two_first_part(example_seq = 'vvvvvv')
    35

    """
    Roy = cycle('roygbv')

    if example_seq:
        code_seq = example_seq
    else:
        code_seq = next(gen_reader(_day2_file)).strip()

    main_tally = 0

    def roy_plus():
        nonlocal main_tally
        main_tally += 1
        return next(Roy)

    r = next(Roy)

    for c in code_seq:
        if c == r:
            main_tally += 6
            continue
        else:
            while c != r:
                r = roy_plus()

    return main_tally

def two_second_part(example_seq: str = None):
    """
    rearrange existing example seq to travel farthest differences first,
    then provide that total distance traveled

    >>> two_second_part('rybryb') # rearr to rrbbyy
    32

    >>> two_second_part('vrvbvg') # rearr to rvvvbg
    33

    >>> two_second_part('groovyyoyo')
    55

    >>> two_second_part('roygbvroygbvroygbv')
    103

    """
    Roy = cycle('roygbv')

    if example_seq:
        code_seq = example_seq
    else:
        code_seq = next(gen_reader(_day2_file)).strip()

    # so the letters would always follow sameish pattern:
    # start on r, so r is the furthest each time.
    # when out of r's, v would be next,
    # then b, then g, y, o
    golden_order = "rvbgyo"
    new_order = ""

    code_seq_breakdown = Counter(code_seq)
    for g in golden_order:
        n = code_seq_breakdown[g]
        new_order += (g * n)
    #return new_order
    return two_first_part(new_order)


def controller():
    parser = argparse.ArgumentParser()
    parser.add_argument("day", help="The day number. e.g. 'one' or 'two'")
    parser.add_argument("-s", "--second-part", help="Switch second part", action="store_true", default=False)
    parser.add_argument("-i", "--info", help="Print arbitrary info lines", action="store_true", default=False)

    days = {
            "one": [one_first_part, one_second_part],
            "two": [two_first_part, two_second_part],
            }

    args = parser.parse_args()
    if args.day == "pass":
        print("Trigger pass")
        return

    def info_printer(x):
        if args.info:
            print(f"Info: {x}")

    try:
        day = days[args.day]
        info_printer(f"Selected day {args.day}")
    except KeyError:
        print(f"Day {args.day} not figured yet")
        return

    if args.second_part:
        info_printer(f"trigger second part: func: {day[1].__name__}")
        if len(day) > 1:
            print(f"Day {args.day} part 2 answer:\n{day[1]()}")
        else:
            print(f"Day {args.day} part 2 not figured yet")
            return
    else:
        info_printer(f"trigger first part: func: {day[0].__name__}")
        print(f"Day {args.day} part 1 answer:\n{day[0]()}")

if __name__ == "__main__":
    controller()

