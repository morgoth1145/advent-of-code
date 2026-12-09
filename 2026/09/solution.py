import lib.aoc
import lib.grid

# Matches, blocked
CONNECTIONS = {
    '|': ([(0, -1), (0, 1)],
          [(-1, 0), (1, 0)]),
    '-': ([(-1, 0), (1, 0)],
          [(0, -1), (0, 1)]),
    'F': ([(0, 1), (1, 0)],
          [(0, -1), (-1, 0)]),
    '7': ([(-1, 0), (0, 1)],
          [(1, 0), (0, -1)]),
    'L': ([(0, -1), (1, 0)],
          [(0, 1), (-1, 0)]),
    'J': ([(-1, 0), (0, -1)],
          [(1, 0), (0, 1)]),
}

def calc_print_cost(grid):
    cost = 0

    for (x, y), c in grid.items():
        factor = 1 + y + 1000*x
        match c:
            case '|': cost += 2 * factor
            case '-': cost += 3 * factor
            case 'F': cost += 5 * factor
            case '7': cost += 7 * factor
            case 'L': cost += 11 * factor
            case 'J': cost += 13 * factor

    return cost

def blocked_connection(grid, coord, target_coord):
    if coord not in grid:
        return True
    if target_coord not in grid:
        return True

    c = grid[coord]
    if c == '#':
        return True
    if c == '.':
        return False

    match_deltas, mismatch_deltas = CONNECTIONS[c]

    x, y = coord
    tx, ty = target_coord
    dx, dy = tx-x, ty-y

    if (dx, dy) in mismatch_deltas:
        return True
    return False

def has_connection(grid, coord, target_coord):
    if coord not in grid:
        return False
    if target_coord not in grid:
        return False

    c = grid[coord]
    if c not in CONNECTIONS:
        return False

    match_deltas, mismatch_deltas = CONNECTIONS[c]

    x, y = coord
    tx, ty = target_coord
    dx, dy = tx-x, ty-y

    if (dx, dy) in match_deltas:
        return True
    return False

def deduce_traces(grid):
    deduced = False

    for (x, y), c in grid.items():
        if c != '.':
            continue

        for test_c, (match_deltas, mismatch_deltas) in CONNECTIONS.items():
            forced = True
            for dx, dy in mismatch_deltas:
                test_coord = x+dx, y+dy
                if not blocked_connection(grid, (x+dx, y+dy), (x, y)):
                    forced = False
                    break
            if forced:
                deduced = True
                grid[x,y] = test_c
                break

            connected = True
            for dx, dy in match_deltas:
                test_coord = x+dx, y+dy
                if not has_connection(grid, (x+dx, y+dy), (x, y)):
                    connected = False
                    break

            if connected:
                deduced = True
                grid[x,y] = test_c
                break

    return deduced

def part1(s):
    grid = lib.grid.FixedGrid.parse(s)

    while deduce_traces(grid):
        pass

    answer = calc_print_cost(grid)

    lib.aoc.give_answer(2026, 9, 1, answer)

def part2(s):
    pass

INPUT = lib.aoc.get_input(2026, 9)
part1(INPUT)
part2(INPUT)
