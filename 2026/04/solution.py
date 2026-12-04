import lib.aoc

def minimal_match(barcode):
    n = 0

    while True:
        n += 1

        # If there are 0 or 1 *unique* fixed colors for a position
        # it is valid. If there are 2 or more then there's a conflict
        # and we need to keep searching.
        if all(len(set(barcode[i::n]) - {'?'}) <= 1
               for i in range(n)):
            return n

def part1(s):
    answer = sum(map(minimal_match, s.splitlines()))

    lib.aoc.give_answer(2026, 4, 1, answer)

def part2(s):
    answer = minimal_match(s.replace('\n', ''))

    lib.aoc.give_answer(2026, 4, 2, answer)

INPUT = lib.aoc.get_input(2026, 4)
part1(INPUT)
part2(INPUT)
