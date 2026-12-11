import lib.aoc

def parse_input(s):
    for line in s.splitlines():
        left, right = line.split(' = ')
        if 'if' in right:
            right, cond = right.split(' if ')
        else:
            cond = 'True'
        yield left, right, cond

def part1(s):
    acc = 2026

    for _, eq, cond in parse_input(s):
        if eval(cond):
            acc = eval(eq)

    answer = acc

    lib.aoc.give_answer(2026, 11, 1, answer)

def part2(s):
    pass

INPUT = lib.aoc.get_input(2026, 11)
part1(INPUT)
part2(INPUT)
