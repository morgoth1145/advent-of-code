import collections

import lib.aoc

def solve(s, num, lowest=False):
    c = collections.Counter(map(int, s.split()))

    answer = 1

    for val, _ in c.most_common()[slice(-num,len(c)) if lowest
                                  else slice(num)]:
        answer *= val

    return answer

def part1(s):
    answer = solve(s, 3)
    lib.aoc.give_answer(2026, 1, 1, answer)

def part2(s):
    answer = solve(s, 3, lowest=True)
    lib.aoc.give_answer(2026, 1, 2, answer)

INPUT = lib.aoc.get_input(2026, 1)
part1(INPUT)
part2(INPUT)
