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
    valid_ranges = [(2026, 2026)]

    info = list(parse_input(s))

    for idx, (_, eq, cond) in enumerate(info[::-1]):
        new_ranges = []

        for this_range in valid_ranges:
            range_low, range_high = this_range

            if ' + ' in eq:
                a, b = eq.split(' + ')
                assert(a == 'acc')

                b = int(b)

                inv_low = range_low - b
                inv_high = range_high - b
            else:
                a, b = eq.split(' - ')
                assert(b == 'acc')

                a = int(a)

                inv_low = a - range_high
                inv_high = a - range_low

            if cond == 'True':
                new_ranges.append((inv_low, inv_high))
                continue
            else:
                acc, op, val = cond.split()
                val = int(val)
                if op == '>':
                    if inv_high > val:
                        inv_low = max(inv_low, val+1)
                        inv_high = max(inv_high, val+1)
                    else:
                        inv_low = inv_high = None

                    if range_low <= val:
                        alt_low = min(range_low, val)
                        alt_high = min(range_high, val)
                    else:
                        alt_low = alt_high = None
                elif op == '<':
                    if inv_low < val:
                        inv_low = min(inv_low, val-1)
                        inv_high = min(inv_high, val-1)
                    else:
                        inv_low = inv_high = None

                    if range_high >= val:
                        alt_low = max(range_low, val)
                        alt_high = max(range_high, val)
                    else:
                        alt_low = alt_high = None
                else:
                    assert(False)

                if inv_low is None:
                    if alt_low is None:
                        continue
                    new_ranges.append((alt_low, alt_high))
                elif alt_low is None:
                    new_ranges.append((inv_low, inv_high))
                else:
                    if alt_low <= inv_low:
                        if alt_high+1 >= inv_low:
                            new_ranges.append((min(alt_low, inv_low),
                                               max(alt_high, inv_high)))
                        else:
                            new_ranges.append((inv_low, inv_high))
                            new_ranges.append((alt_low, alt_high))
                    else:
                        assert(inv_low <= alt_low)
                        if inv_high+1 >= alt_low:
                            new_ranges.append((min(alt_low, inv_low),
                                               max(alt_high, inv_high)))
                        else:
                            new_ranges.append((inv_low, inv_high))
                            new_ranges.append((alt_low, alt_high))

        valid_ranges = new_ranges

    answer = 0

    for range_low, range_high in valid_ranges:
        answer += range_high - range_low + 1

    lib.aoc.give_answer(2026, 11, 2, answer)

INPUT = lib.aoc.get_input(2026, 11)
part1(INPUT)
part2(INPUT)
