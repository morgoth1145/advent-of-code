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
    regions = []

    for g in s.split('\n\n'):
        regions.append(lib.grid.FixedGrid.parse(g))

    instruction_counts = []

    for idx, r in enumerate(regions):
        grid = r

        robots = []
        for coord, c in grid.items():
            if c == '@':
                robots.append(coord)

        targets = []
        for r in robots:
            seen = {r}
            todo = [r]
            t = None

            while todo and t is None:
                p = todo.pop()
                for n in grid.neighbors(*p):
                    if n in seen:
                        continue
                    seen.add(n)
                    c = grid[n]
                    if c == 'S':
                        t = n
                        break
                    if c != '#':
                        todo.append(n)

            assert(t is not None)
            targets.append(t)

        robots = tuple(robots)
        targets = tuple(targets)

        def neighbor_fn(state):
            for dx, dy in [(-1, 0),
                           (1, 0),
                           (0, 1),
                           (0, -1)]:
                new_state = []
                any_moved = False
                for x, y in state:
                    n = x+dx, y+dy
                    if grid[n] in '.@S':
                        new_state.append(n)
                        any_moved = True
                    else:
                        assert(grid[n] == '#')
                        new_state.append((x, y))

                if any_moved:
                    yield tuple(new_state), 1
        graph = lib.graph.make_lazy_graph(neighbor_fn)

        def end_fn(state):
            return all(grid[c] == 'S'
                       for c in state)

        # TODO: Test an "individual search" per robot to calculate the distance
        # That's probably a better heuristic!
        def heuristic(state):
            distances = []
            for (x, y), (tx, ty) in zip(state, targets):
                distances.append(abs(x-tx) + abs(y-ty))
            return max(distances)

        instructions = lib.graph.find_shortest_path_length(graph,
                                                           robots,
                                                           targets,
                                                           heuristic)

        instruction_counts.append(instructions)

    answer = 1

    for inst in instruction_counts:
        answer *= inst

    lib.aoc.give_answer(2026, 10, 2, answer)

INPUT = lib.aoc.get_input(2026, 10)
part1(INPUT)
part2(INPUT)
