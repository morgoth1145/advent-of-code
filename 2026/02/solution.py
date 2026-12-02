import collections

import lib.aoc

def gen_seq():
    while True:
        yield from 'roygbv'

def part1(s):
    answer = 0

    seq = gen_seq()
    next(seq)

    for c in s:
        answer += 1
        while next(seq) != c:
            answer += 1

    lib.aoc.give_answer(2026, 2, 1, answer)

def part2(s):
    answer = 0

    seq = gen_seq()
    next(seq)

    c = collections.Counter(s)

    for target in 'rvbgyo':
        n = c[target]
        for _ in range(n):
            answer += 1
            while next(seq) != target:
                answer += 1

    lib.aoc.give_answer(2026, 2, 2, answer)

INPUT = lib.aoc.get_input(2026, 2)
part1(INPUT)
part2(INPUT)
