import lib.aoc
import lib.grid

def solve(s, allow_rotations=False):
    grid = lib.grid.FixedGrid.parse(s)

    trees_per_col = {
        x: set(y for y, c in enumerate(grid.col(x))
               if c == '#')
        for x in grid.x_range
    }

    answer = 0

    for x1 in grid.x_range:
        for y1, c in enumerate(grid.col(x1)):
            if c != '#':
                continue
            for x2 in range(x1+1, grid.width):
                dx = x2 - x1

                if allow_rotations:
                    # Rotated squares can have two increasing-x sides
                    # Only take one of them to avoid double counting
                    y2_range = [y2 for y2 in trees_per_col[x2]
                                if y2 >= y1]
                else:
                    if grid[x2,y1] != '#':
                        continue
                    y2_range = [y1]

                for y2 in y2_range:
                    dy = y2 - y1

                    x3, y3 = x2 - dy, y2 + dx
                    if (x3, y3) not in grid or grid[x3,y3] != '#':
                        continue

                    x4, y4 = x3 - dx, y3 - dy
                    if (x4, y4) not in grid or grid[x4,y4] != '#':
                        continue

                    answer += 1

    return answer

def part1(s):
    answer = solve(s)

    lib.aoc.give_answer(2026, 3, 1, answer)

def part2(s):
    answer = solve(s, allow_rotations=True)

    lib.aoc.give_answer(2026, 3, 2, answer)

INPUT = lib.aoc.get_input(2026, 3)
part1(INPUT)
part2(INPUT)
