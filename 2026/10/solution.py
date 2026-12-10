import lib.aoc
import lib.graph
import lib.grid

def part1(s):
    regions = []

    for g in s.split('\n\n'):
        regions.append(lib.grid.FixedGrid.parse(g))

    instruction_counts = []

    for r in regions:
        grid = r

        robots = []
        for coord, c in grid.items():
            if c == '@':
                robots.append(coord)

        def neighbor_fn(coord):
            for n in grid.neighbors(*coord):
                c = grid[n]
                if c in '.@S':
                    yield n, 1
        graph = lib.graph.make_lazy_graph(neighbor_fn)

        instructions = 0

        def end_fn(coord):
            return grid[coord] == 'S'

        for robot in robots:
            instructions += lib.graph.find_shortest_path_length_fuzzy_end(graph,
                                                                          robot,
                                                                          end_fn)

        instruction_counts.append(instructions)

    answer = 1

    for inst in instruction_counts:
        answer *= inst

    lib.aoc.give_answer(2026, 10, 1, answer)

def part2(s):
    pass

INPUT = lib.aoc.get_input(2026, 10)
part1(INPUT)
part2(INPUT)
