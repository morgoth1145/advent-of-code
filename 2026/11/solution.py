import lib.aoc

def parse_input(s):
    for line in s.splitlines():
        left, right = line.split(' = ')
        parts = right.split()
        if parts[1] == '+':
            assert(parts[0] == 'acc')
            op = '+'
            val = int(parts[2])
        else:
            assert(parts[1] == '-')
            assert(parts[2] == 'acc')
            op = '-'
            val = int(parts[0])

        if len(parts) == 3:
            cond = 'True'
            cond_val = 0
        else:
            cond = parts[5]
            cond_val = int(parts[6])

        yield op, val, cond, cond_val

def part1(s):
    answer = 2026

    for op, val, cond, cond_val in parse_input(s):
        if cond == '>' and answer <= cond_val:
            continue
        elif cond == '<' and answer >= cond_val:
            continue

        if op == '+':
            answer += val
        else:
            answer = val - answer

    lib.aoc.give_answer(2026, 11, 1, answer)

def part2(s):
    valid_ranges = [(2026, 2026)]

    for op, val, cond, cond_val in list(parse_input(s))[::-1]:
        new_ranges = []

        for R in valid_ranges:
            if op == '+':
                R_inv = [r - val for r in R]
            else: # -
                R_inv = [val - r for r in R[::-1]]

            if cond == 'True':
                new_ranges.append(R_inv)
                continue

            if cond == '>':
                if R_inv[1] > cond_val:
                    R_inv = [max(r, cond_val+1) for r in R_inv]
                else:
                    R_inv = None

                if R[0] <= cond_val:
                    R = [min(r, cond_val) for r in R]
                else:
                    R = None
            else: # <
                if R_inv[0] < cond_val:
                    R_inv = [min(r, cond_val-1) for r in R_inv]
                else:
                    R_inv = None

                if R[1] >= cond_val:
                    R = [max(r, cond_val) for r in R]
                else:
                    R = None

            if R_inv is None:
                if R is None:
                    continue
                new_ranges.append(R)
            elif R is None:
                new_ranges.append(R_inv)
            else:
                # Merge direct neighbors
                L, R = sorted([R, R_inv])
                if L[1]+1 == R[0]:
                    new_ranges.append((L[0], R[1]))
                else:
                    new_ranges.append(L)
                    new_ranges.append(R)

        valid_ranges = new_ranges

    answer = 0

    for range_low, range_high in valid_ranges:
        answer += range_high - range_low + 1

    lib.aoc.give_answer(2026, 11, 2, answer)

INPUT = lib.aoc.get_input(2026, 11)
part1(INPUT)
part2(INPUT)
