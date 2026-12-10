import lib.aoc
import lib.graph
import lib.grid

def parse_regions(s):
    '''Returns a grid, robots, distance_map tuple
    grid is the raw grid from the input
    robots is a list of the robot start cells
    distance_map is a map of each cell coordinate to how far away
        it is from its shelter
    '''
    for g in s.split('\n\n'):
        grid = lib.grid.FixedGrid.parse(g)

        robots = [coord
                  for coord, c in grid.items()
                  if c == '@']
        shelters = [coord
                    for coord, c in grid.items()
                    if c == 'S']

        distance_map = {coord: 0
                        for coord in shelters}
        todo = set(shelters)
        steps = 0

        while todo:
            next_todo = set()

            for x, y in todo:
                distance_map[x, y] = steps
                for n in grid.neighbors(x, y):
                    if n in distance_map:
                        continue
                    c = grid[n]
                    if c != '#':
                        next_todo.add(n)

            steps += 1
            todo = next_todo

        yield grid, robots, distance_map

def part1(s):
    answer = 1

    for grid, robots, distance_map in parse_regions(s):
        instructions = sum(distance_map[r]
                           for r in robots)
        answer *= instructions

    lib.aoc.give_answer(2026, 10, 1, answer)

def part2(s):
    answer = 1

    for grid, robots, distance_map in parse_regions(s):
        robots = tuple(robots)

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

        def heuristic(state):
            return max(distance_map[r]
                       for r in state)

        instructions = lib.graph.find_shortest_path_length_fuzzy_end(graph,
                                                                     robots,
                                                                     end_fn,
                                                                     heuristic)
        answer *= instructions

    lib.aoc.give_answer(2026, 10, 2, answer)

INPUT = lib.aoc.get_input(2026, 10)
part1(INPUT)
part2(INPUT)
