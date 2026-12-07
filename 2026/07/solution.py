import z3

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

def parse_input2(s):
    rules = []

    for line in s.splitlines():
        parts = line.split()

        if 'is at' in line:
            loc, _, _, pos = parts
            x, y = pos.split(',')
            x, y = int(x), int(y)
            rules.append(('fixed', loc, x, y))
        elif 'is between' in line:
            loc, _, _, loc2, _, loc3 = parts
            rules.append(('between', loc, loc2, loc3))
        else:
            loc, _, delta, _, loc2 = parts
            dx, dy = delta.split(',')
            dx, dy = int(dx), int(dy)
            rules.append(('delta', loc, loc2, dx, dy))

    return rules

def part2(s):
    rules = parse_input2(s)

    v = {}

    def get_vars(name):
        if name in v:
            return v[name]
        x = z3.Real(name+'_x')
        y = z3.Real(name+'_y')
        v[name] = x,y
        return x,y

    s = z3.Solver()

    for r in rules:
        op = r[0]
        if op == 'fixed':
            _, loc, x, y = r
            lx, ly = get_vars(loc)
            s.add(lx == x)
            s.add(ly == y)
            continue
        if op == 'delta':
            _, loc, loc2, dx, dy = r
            lx, ly = get_vars(loc)
            lx2, ly2 = get_vars(loc2)
            s.add(lx == lx2 + dx)
            s.add(ly == ly2 + dy)
            continue
        if op == 'between':
            _, loc, loc1, loc2 = r
            lx, ly = get_vars(loc)
            lx1, ly1 = get_vars(loc1)
            lx2, ly2 = get_vars(loc2)
            s.add(lx - lx1 == lx2 - lx)
            s.add(ly - ly1 == ly2 - ly)
            continue

    assert(z3.sat == s.check())

    x, y = get_vars('X')
    x = s.model()[x].as_long()
    y = s.model()[y].as_long()

    answer = f'{x},{y}'

    lib.aoc.give_answer(2026, 7, 2, answer)

INPUT = lib.aoc.get_input(2026, 7)
part1(INPUT)
part2(INPUT)
