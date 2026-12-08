import math

import lib.aoc

def solve(s, password_offset = 0):
    seed, start, length = s.splitlines()

    seed = seed.split(': ')[1]
    start = int(start.split(': ')[1])
    length = int(length.split(': ')[1])

    def get_char(char_idx):
        while char_idx > len(seed):
            # Find which copy iteration we're on (lower bound)
            copy_n = math.isqrt((char_idx - len(seed)) * 2)
            expanded_length = len(seed) + copy_n * (copy_n - 1) // 2

            # copy_n is sometimes one iteration too low
            if expanded_length + copy_n < char_idx:
                expanded_length += copy_n
                copy_n += 1

            char_idx = 2 * copy_n - char_idx + expanded_length

        return seed[char_idx-1]

    return ''.join(get_char(idx+password_offset)
                   for idx in range(start, start+length))

def part1(s):
    answer = solve(s)

    lib.aoc.give_answer(2026, 8, 1, answer)

def part2(s):
    answer = solve(s, 100000000000000)

    lib.aoc.give_answer(2026, 8, 2, answer)

INPUT = lib.aoc.get_input(2026, 8)
part1(INPUT)
part2(INPUT)
