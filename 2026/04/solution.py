import lib.aoc

def minimal_match(barcode_pattern):
    n = 0

    while True:
        n += 1

        groups = []

        rem = barcode_pattern

        while len(rem) > 0:
            part = rem[:n]
            rem = rem[n:]
            while len(part) < n:
                part += '?'

            groups.append(list(part))

        result = ['?'] * n

        for g in groups:
            bad = False
            for i, (c, c2) in enumerate(zip(result, g)):
                if c2 != '?':
                    if c == '?':
                        result[i] = c2
                    elif c != c2:
                        result[i] = 'BAD'
                        bad = True
            if bad:
                break

        if all(c != 'BAD' for c in result):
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
