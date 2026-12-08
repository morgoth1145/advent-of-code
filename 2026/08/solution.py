import lib.aoc

def parse_input(s):
    seed, start, length = s.splitlines()

    seed = seed.split(': ')[1]
    start = int(start.split(': ')[1])
    length = int(length.split(': ')[1])

    return seed, start, length

def grow(seed, n):
    return seed + seed[n:n+n+1][::-1]

def part1(s):
    seed, start, length = parse_input(s)

    target = start + length

    n = 0
    while len(seed) < target:
        seed = grow(seed, n)
        n += 1

    answer = seed[start-1:start+length-1]

    lib.aoc.give_answer(2026, 8, 1, answer)

def part2(s):
    pass

INPUT = lib.aoc.get_input(2026, 8)
part1(INPUT)
part2(INPUT)
