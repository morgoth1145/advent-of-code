import lib.aoc

def parse_input(s):
    buttons = []

    for b in s.split():
        b = b[1:-1]

        if b[0] == '*':
            buttons.append(('*', int(b[1:])))
        elif b[0] == '/':
            buttons.append(('/', int(b[1:])))
        elif b == 'oct':
            buttons.append(('oct',))
        elif b == 'bksp':
            buttons.append(('bksp',))
        elif '->' in b:
            a, b = b.split('->')
            buttons.append(('->', a, b))
        else:
            buttons.append(('', int(b)))

    return buttons

def part1(s):
    buttons = parse_input(s)

    seen = set()
    seen.add(0)

    states = {0}

    for _ in range(3):
        new_states = set()

        for b in buttons:
            for s in states:
                op = b[0]
                if op == '':
                    s = s * 10 + b[1]
                elif op == '*':
                    s *= b[1]
                elif op == '/':
                    s //= b[1]
                elif op == '->':
                    s = int(str(s).replace(b[1], b[2]))
                elif op == 'oct':
                    s = int(oct(s)[2:])
                elif op == 'bksp':
                    s //= 10

                if s not in seen:
                    seen.add(s)
                    new_states.add(s)

        states = new_states

    answer = sum(seen)

    lib.aoc.give_answer(2026, 5, 1, answer)

def part2(s):
    buttons = parse_input(s)

    seen = set()
    seen.add(0)

    states = {0}

    while len(states) > 0:
        new_states = set()

        for b in buttons:
            for s in states:
                op = b[0]
                if op == '':
                    s = s * 10 + b[1]
                elif op == '*':
                    s *= b[1]
                elif op == '/':
                    s //= b[1]
                elif op == '->':
                    s = int(str(s).replace(b[1], b[2]))
                elif op == 'oct':
                    s = int(oct(s)[2:])
                elif op == 'bksp':
                    s //= 10

                if len(str(s)) > 4:
                    continue

                if s not in seen:
                    seen.add(s)
                    new_states.add(s)

        states = new_states

    answer = sum(seen)

    lib.aoc.give_answer(2026, 5, 2, answer)

INPUT = lib.aoc.get_input(2026, 5)
part1(INPUT)
part2(INPUT)
