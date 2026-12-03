import lib.aoc
import lib.grid

def part1(s):
    grid = lib.grid.FixedGrid.parse(s)

    known_squares = set()

    for (x1, y1), c1 in grid.items():
        if c1 != '#':
            continue
        for (x2, y2), c2 in grid.items():
            if c2 != '#':
                continue
            if x1 == x2 or y1 == y2:
                continue
            if abs(x2-x1) != abs(y2-y1):
                continue
            if grid[x1,y2] != '#' or grid[x2,y1] != '#':
                continue

            key = (min(x1, x2),
                   max(x1, x2),
                   min(y1, y2),
                   max(y1, y2))

            known_squares.add(key)

    answer = len(known_squares)

    lib.aoc.give_answer(2026, 3, 1, answer)

def part2(s):
    pass

INPUT = lib.aoc.get_input(2026, 3)
part1(INPUT)
part2(INPUT)
