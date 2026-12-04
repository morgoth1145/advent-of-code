import lib.aoc

CODES = 'roygbv'

def make_choices(part):
    output = []

    for c in part:
        if c == '?':
            output.append(CODES)
        else:
            assert(c in CODES)
            output.append(c)

    return output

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

            groups.append(make_choices(part))

        seed = groups[0]
        for g in groups[1:]:
            for i, (opts, opts2) in enumerate(zip(seed, g)):
                rem_opts = list(set(opts) & set(opts2))
                seed[i] = rem_opts

        if all(len(opts) > 0
               for opts in seed):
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
