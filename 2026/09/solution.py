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
                broken = False
                for dx, dy in match_deltas:
                    if blocked_connection(grid, (x+dx, y+dy), (x, y)):
                        broken = True
                        break
                if broken:
                    # Can happen in part 2 due to invalid backtracking search
                    break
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
                broken = False
                for dx, dy in mismatch_deltas:
                    if has_connection(grid, (x+dx, y+dy), (x, y)):
                        broken = True
                        break
                if broken:
                    # Can happen in part 2 due to invalid backtracking search
                    break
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

VALID = 0
INVALID = 1
INCOMPLETE = 2

def test_grid(grid):
    grid_size = grid.width * grid.height
    blocked = sum(c == '#' for _, c in grid.items())
    resolved_circuits = 0
    unresolved_circuits = sum(c == '.' for _, c in grid.items())

    handled = set()

    # Returns size, status
    # Status - True if it's a closed circuit, False otherwise
    def flood(x, y, c):
        if c in '.#':
            return 0, False

        if (x, y) in handled:
            return 0, False # Might be closed but was already handled

        circuit = {(x, y)}
        todo = [(x, y)]
        complete = True

        while todo:
            x, y = todo.pop()
            c = grid[x,y]

            match_deltas, _ = CONNECTIONS[c]
            for dx, dy in match_deltas:
                nx, ny = x+dx, y+dy
                if (nx,ny) in circuit:
                    continue
                nc = grid[nx,ny]
                if nc == '.':
                    complete = False
                    continue
                circuit.add((nx,ny))
                todo.append((nx,ny))

        handled.update(circuit)
        return len(circuit), complete

    for (x, y), c in grid.items():
        circuit_size, closed = flood(x, y, c)
        resolved_circuits += circuit_size
        if closed:
            if blocked + circuit_size == grid_size:
                return VALID
            else:
                # Cannot be valid - some circuits were closed prematurely!
                return INVALID

    if unresolved_circuits > 0:
        return INCOMPLETE

    assert(False)

BEST_PROG = None

def finalize_grid_backtracking(grid):
    global BEST_PROG

    # Not necessarily a cheap copy
    grid = lib.grid.FixedGrid.from_dict(grid.to_dict())

    while deduce_traces(grid):
        pass

    grid_status = test_grid(grid)
    if grid_status == INVALID:
        return None
    if grid_status == VALID:
        return grid

    rem = sum(1 for _, c in grid.items() if c == '.')
    if BEST_PROG is None or BEST_PROG > rem:
        BEST_PROG = rem
        print(rem)

    for (x, y), c in grid.items():
        if c != '.':
            continue

        for test_c, (match_deltas, mismatch_deltas) in CONNECTIONS.items():
            allowed = True
            for dx, dy in match_deltas:
                test_coord = x+dx, y+dy
                if blocked_connection(grid, (x+dx, y+dy), (x, y)):
                    allowed = False
                    break
            if not allowed:
                continue

            for dx, dy in mismatch_deltas:
                test_coord = x+dx, y+dy
                if has_connection(grid, (x+dx, y+dy), (x, y)):
                    allowed = False
                    break
            if not allowed:
                continue

            grid[x,y] = test_c

            sub_grid = finalize_grid_backtracking(grid)
            if sub_grid is not None:
                return sub_grid

            grid[x,y] = '.' # Restore, no good reason

        return None # No option worked so backtrack

    return None # Must not have been connected

def part2(s):
    grid = lib.grid.FixedGrid.parse(s)

    grid = finalize_grid_backtracking(grid)

    answer = calc_print_cost(grid)

    lib.aoc.give_answer(2026, 9, 2, answer)

INPUT = lib.aoc.get_input(2026, 9)
part1(INPUT)
part2(INPUT)
