import collections
import functools

import lib.aoc

@functools.cache
def dist(current, target):
    if current == target:
        return 6
    c_idx = 'roygbv'.index(current)
    t_idx = 'roygbv'.index(target)
    return (t_idx - c_idx) % 6

def part1(s):
    place = 'r'

    answer = 0
    for target in s:
        answer += dist(place, target)
        place = target

    lib.aoc.give_answer(2026, 2, 1, answer)

def part2(s):
    c = collections.Counter(s)

    place = 'r'

    answer = 0
    for target in 'rvbgyo':
        n = c[target]
        if n > 0:
            answer += dist(place, target)
            place = target
            answer += 6 * (n-1)

    lib.aoc.give_answer(2026, 2, 2, answer)

INPUT = lib.aoc.get_input(2026, 2)
part1(INPUT)
part2(INPUT)
