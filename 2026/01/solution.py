import collections

import lib.aoc

def part1(s):
    c = collections.Counter(map(int, s.split()))

    nums = sorted((num, val) for val, num in c.items())

    (_, a), (_, b), (_, c) = nums[-3:]

    answer = a*b*c

    lib.aoc.give_answer(2026, 1, 1, answer)

def part2(s):
    c = collections.Counter(map(int, s.split()))

    nums = sorted((num, val) for val, num in c.items())

    (_, a), (_, b), (_, c) = nums[:3]

    answer = a*b*c

    lib.aoc.give_answer(2026, 1, 2, answer)

INPUT = lib.aoc.get_input(2026, 1)
part1(INPUT)
part2(INPUT)
