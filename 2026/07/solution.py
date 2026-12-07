import z3

import lib.aoc

def solve(s, target):
    solver = z3.Solver()

    v = {}

    def get_vars(name):
        if name in v:
            return v[name]
        x = z3.Real(name+'_x')
        y = z3.Real(name+'_y')
        v[name] = x,y
        return x,y

    for line in s.replace(',', ' ').splitlines():
        match line.split():
            case loc, 'is', 'at', x, y:
                lx, ly = get_vars(loc)
                solver.add(lx == x)
                solver.add(ly == y)
                continue
            case loc, 'is', dx, dy, 'from', loc2:
                lx, ly = get_vars(loc)
                lx2, ly2 = get_vars(loc2)
                solver.add(lx == lx2 + dx)
                solver.add(ly == ly2 + dy)
                continue
            case loc, 'is', 'between', loc1, 'and', loc2:
                lx, ly = get_vars(loc)
                lx1, ly1 = get_vars(loc1)
                lx2, ly2 = get_vars(loc2)
                solver.add(lx - lx1 == lx2 - lx)
                solver.add(ly - ly1 == ly2 - ly)
                continue

    assert(z3.sat == solver.check())

    x, y = v[target]

    m = solver.model()

    return f'{m[x].as_long()},{m[y].as_long()}'

def part1(s):
    answer = solve(s, 'SHOVEL')

    lib.aoc.give_answer(2026, 7, 1, answer)

def part2(s):
    answer = solve(s, 'X')

    lib.aoc.give_answer(2026, 7, 2, answer)

INPUT = lib.aoc.get_input(2026, 7)
part1(INPUT)
part2(INPUT)
