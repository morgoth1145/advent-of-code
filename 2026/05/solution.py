import lib.aoc

def parse_button(b):
    match b[1:-1]:
        case 'oct':
            return lambda v: int(oct(v)[2:])
        case 'bksp':
            return lambda v: v // 10
        case s if '*' in s:
            mul = int(s[1:])
            return lambda v: v * mul
        case s if '/' in s:
            div = int(s[1:])
            return lambda v: v // div
        case s if '->' in s:
            a, b = s.split('->')
            return lambda v: int(str(v).replace(a, b))
        case s:
            dig = int(s)
            return lambda v: 10*v + dig

def solve(s, display_length, max_presses=None):
    buttons = list(map(parse_button, s.split()))

    max_value = 10**display_length - 1

    seen = {0}

    states = {0}
    while len(states) > 0:
        states = {v
                  for s in states
                  for b in buttons
                  if (v := b(s)) <= max_value} - seen
        seen.update(states)

        if max_presses is not None:
            if max_presses == 1:
                break
            max_presses -= 1

    return sum(seen)

def part1(s):
    answer = solve(s, 4, max_presses=3)

    lib.aoc.give_answer(2026, 5, 1, answer)

def part2(s):
    answer = solve(s, 4)

    lib.aoc.give_answer(2026, 5, 2, answer)

INPUT = lib.aoc.get_input(2026, 5)
part1(INPUT)
part2(INPUT)
