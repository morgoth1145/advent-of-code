import collections

import lib.aoc
import lib.graph
import lib.grid

def part1(s):
    groups = s.split('\n\n')
    rooms = groups[::3]
    rooms = [r[r.index('"')+1:-2] for r in rooms]
    recursives = [lib.grid.FixedGrid.parse(m)
                  for m in groups[1::3]]
    mundanes = [lib.grid.FixedGrid.parse(m)
                for m in groups[2::3]]

    distance_maps = {}

    for room, m in zip(rooms, mundanes):
        boundary = set()
        for x in range(m.width):
            boundary.add((x, 0))
            boundary.add((x, m.height-1))
        for y in range(m.height):
            boundary.add((0, y))
            boundary.add((m.width-1, y))

        def neighbor_fn(coord):
            for n in m.neighbors(*coord):
                if m[n] != '#':
                    yield n, 1

        g = lib.graph.make_lazy_graph(neighbor_fn)

        distances = collections.defaultdict(list)

        for pos in boundary:
            if m[pos] == '#':
                continue

            for n, dist in lib.graph.all_reachable(g, pos):
                if n in boundary:
                    distances[pos].append((n, dist))

        distance_maps[room] = distances

    old_distance_maps = distance_maps
    map_width, map_height = mundanes[0].width, mundanes[0].height

    RECURSIONS = 8

    # Recursions
    for expand_n in range(RECURSIONS+1): # Include the maze at the end
        new_distance_maps = {}

        for room, recurse in zip(rooms, recursives):
            def neighbor_fn(pos):
                x, y = pos

                cell_x, off_x = divmod(x, map_width)
                cell_y, off_y = divmod(y, map_height)

                # Link to neighbor rooms
                if off_x == 0:
                    if cell_x > 0:
                        yield (x-1, y), 1
                if off_x == map_width-1:
                    if cell_x < recurse.width-1:
                        yield (x+1, y), 1

                if off_y == 0:
                    if cell_y > 0:
                        yield (x, y-1), 1
                if off_y == map_height-1:
                    if cell_y < recurse.height-1:
                        yield (x, y+1), 1

                c = recurse[cell_x,cell_y]
                distances = old_distance_maps[c]

                for (n_x, n_y), dist in distances.get((off_x, off_y), []):
                    exp_x = cell_x * map_width + n_x
                    exp_y = cell_y * map_height + n_y
                    yield (exp_x, exp_y), dist

            g = lib.graph.make_lazy_graph(neighbor_fn)

            boundary = set()

            for (x, y), c in recurse.items():
                dist_map = old_distance_maps.get(c)
                if dist_map is None:
                    continue

                if x == 0:
                    for d_x, d_y in dist_map:
                        if d_x == 0:
                            exp_y = y*map_height + d_y
                            boundary.add((0, exp_y))
                if x == recurse.width-1:
                    exp_x = recurse.width * map_width - 1
                    for d_x, d_y in dist_map:
                        if d_x == map_width-1:
                            exp_y = y*map_height + d_y
                            boundary.add((exp_x, exp_y))

                if y == 0:
                    for d_x, d_y in dist_map:
                        if d_y == 0:
                            exp_x = x*map_width + d_x
                            boundary.add((exp_x, 0))
                if y == recurse.height-1:
                    exp_y = recurse.height * map_height - 1
                    for d_x, d_y in dist_map:
                        if d_y == map_height-1:
                            exp_x = x*map_width + d_x
                            boundary.add((exp_x, exp_y))

            distances = collections.defaultdict(list)

            for pos in boundary:
                for n, dist in lib.graph.all_reachable(g, pos):
                    if n in boundary:
                        distances[pos].append((n, dist))

            new_distance_maps[room] = distances

        old_distance_maps = new_distance_maps
        map_width *= recurse.width
        map_height *= recurse.height

    answer = None

    for (x, y), distances in old_distance_maps['T'].items():
        if x != 0:
            continue

        for (nx, ny), dist in distances:
            if nx == map_width-1:
                if answer is None or answer > dist:
                    answer = dist

    lib.aoc.give_answer(2026, 12, 1, answer)

def part2(s):
    print('There is no part 2 on day 12!')

INPUT = lib.aoc.get_input(2026, 12)
part1(INPUT)
part2(INPUT)
