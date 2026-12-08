import collections
import math
import z3

import lib.aoc

def solve_z3(s, target):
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

def solve_gaussian(s, target):
    # Use gaussian elimination to solve the system of equations
    # TODO: Clean up and generalize as a library

    variables = {}

    def get_var_idx(name):
        if name in variables:
            return variables[name]
        i = len(variables)
        variables[name] = i
        return i

    matrix = []
    results = []

    for line in s.replace(',', ' ').splitlines():
        row = collections.defaultdict(complex)
        result = None
        match line.split():
            case loc, 'is', 'at', x, y:
                l_idx = get_var_idx(loc)
                row[l_idx] = 1
                result = complex(int(x), int(y))
            case loc, 'is', dx, dy, 'from', loc2:
                l_idx = get_var_idx(loc)
                l2_idx = get_var_idx(loc2)
                row[l_idx] = 1
                row[l2_idx] = -1
                result = complex(int(dx), int(dy))
            case loc, 'is', 'between', loc1, 'and', loc2:
                l_idx = get_var_idx(loc)
                l1_idx = get_var_idx(loc1)
                l2_idx = get_var_idx(loc2)
                row[l_idx] = 2
                row[l1_idx] = -1
                row[l2_idx] = -1
                result = complex(0, 0)
        assert(len(row) > 0 and result is not None)
        matrix.append(row)
        results.append(result)

    current_var = 0

    for i in range(len(matrix)):
        selected = None
        while selected is None:
            for j in range(i, len(matrix)):
                if current_var in matrix[j]:
                    selected = j
                    break
            if selected is None:
                current_var += 1

        if selected != i:
            matrix[i], matrix[selected] = matrix[selected], matrix[i]
            results[i], results[selected] = results[selected], results[i]

        row = matrix[i]
        amnt = row[current_var]

        for v in row:
            row[v] /= amnt
        results[i] /= amnt
        matrix[i] = row

        for j in range(len(matrix)):
            if j == i:
                continue
            if current_var not in matrix[j]:
                continue
            o_row = matrix[j]
            m = o_row[current_var]
            for v, a in row.items():
                o_row[v] -= a*m
                if o_row[v] == 0:
                    o_row.pop(v)
            results[j] -= results[i] * m

    var = get_var_idx(target)

    def safe_int(f):
        frac, whole = math.modf(f)
        assert(frac == 0.0)
        return int(whole)

    for i, row in enumerate(matrix):
        if var in row:
            assert(len(row) == 1)
            res = results[i]
            x = safe_int(res.real)
            y = safe_int(res.imag)
            return f'{x},{y}'

##solve = solve_z3
solve = solve_gaussian

def part1(s):
    answer = solve(s, 'SHOVEL')

    lib.aoc.give_answer(2026, 7, 1, answer)

def part2(s):
    answer = solve(s, 'X')

    lib.aoc.give_answer(2026, 7, 2, answer)

INPUT = lib.aoc.get_input(2026, 7)
part1(INPUT)
part2(INPUT)
