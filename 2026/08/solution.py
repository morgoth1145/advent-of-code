import functools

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

@functools.cache
def get_seed_idx(seed, char_idx):
    length = len(seed)

    if char_idx <= length:
        return char_idx

    copy = 1

    while length + copy < char_idx:
        length += copy
        copy += 1

    offset = char_idx - length - 1
    earlier_idx = copy + copy - 1 - offset

    return get_seed_idx(seed, earlier_idx)

def part2(s):
    seed, start, length = parse_input(s)

    answer = ''

    for idx in range(start, start+length):
        orig_idx = get_seed_idx(seed, idx+100000000000000)
        answer += seed[orig_idx-1]

    lib.aoc.give_answer(2026, 8, 2, answer)

INPUT = lib.aoc.get_input(2026, 8)
part1(INPUT)
part2(INPUT)
