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
    pass

INPUT = lib.aoc.get_input(2026, 2)
part1(INPUT)
part2(INPUT)
