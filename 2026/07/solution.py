import lib.aoc

def parse_input(s):
    graph = {}

    for line in s.splitlines():
        parts = line.split()
        loc = parts[0]
        # Ignore duplicates for part 1, they don't matter

        if 'is at' in line:
            loc, _, _, pos = parts
            x, y = pos.split(',')
            x, y = int(x), int(y)
            graph[loc] = ('fixed', x, y)
        elif 'is between' in line:
            loc, _, _, loc2, _, loc3 = parts
            graph[loc] = ('between', loc2, loc3)
        else:
            loc, _, delta, _, loc2 = parts
            dx, dy = delta.split(',')
            dx, dy = int(dx), int(dy)
            graph[loc] = ('delta', loc2, dx, dy)

    return graph

def part1(s):
    graph = parse_input(s)

    def resolve(loc):
        inst = graph[loc]

        inst, args = inst[0], inst[1:]

        if inst == 'fixed':
            x, y = args
            return x, y
        if inst == 'delta':
            other, dx, dy = args
            x, y = resolve(other)
            return x+dx, y+dy
        if inst == 'between':
            loc1, loc2 = args
            x1, y1 = resolve(loc1)
            x2, y2 = resolve(loc2)
            return (x1+x2)//2, (y1+y2)//2
        assert(False)

    x, y = resolve('SHOVEL')
    answer = f'{x},{y}'

    lib.aoc.give_answer(2026, 7, 1, answer)

def part2(s):
    pass

INPUT = lib.aoc.get_input(2026, 7)
part1(INPUT)
part2(INPUT)
