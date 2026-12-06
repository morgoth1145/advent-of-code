import collections

import lib.aoc
import lib.graph

def parse_input(s):
    graph = collections.defaultdict(set)

    for line in s.splitlines():
        a, b = line.split('-')
        a = int(a)
        rest = list(map(int, b.split(',')))
        for n in rest:
            graph[a].add((n, 1))
            graph[n].add((a, 1))

    return graph

def part1(s):
    graph = parse_input(s)

    # The middle is the only light equidistant to all 4 corners
    corner_distances = collections.defaultdict(set)

    for light, neighbors in graph.items():
        if len(neighbors) != 2:
            continue
        for n, dist in lib.graph.all_reachable(graph, light):
            corner_distances[n].add(dist)

    answer = [light
              for light, dists
              in corner_distances.items()
              if len(dists) == 1][0]

    lib.aoc.give_answer(2026, 6, 1, answer)

def solve_part_2(s, knowns, target_light):
    graph = parse_input(s)

    corners = [light
               for light, neighbors in graph.items()
               if len(neighbors) == 2]

    # Try each of the 8 orientations until one matches the knowns
    for c1 in corners:
        for c2 in corners:
            if c2 == c1:
                continue
            dc2 = lib.graph.find_shortest_path_length(graph, c1, c2)
            for c3 in corners:
                if c3 in (c1, c2):
                    continue
                dc3 = lib.graph.find_shortest_path_length(graph, c1, c3)
                if dc2 != dc3:
                    # The corners aren't adjacent to c1!
                    continue
                c4 = list(set(corners) - {c1, c2, c3})[0]

                # Treat c1...c2 as a row, c1...c3 as a column
                col_1, _ = next(lib.graph.find_shortest_paths(graph, c1, c3))
                col_2, _ = next(lib.graph.find_shortest_paths(graph, c2, c4))

                positions = {}
                for y, (col_start, col_end) in enumerate(zip(col_1, col_2)):
                    row, _ = next(lib.graph.find_shortest_paths(graph, col_start, col_end))
                    for x, light in enumerate(row):
                        positions[light] = (x, y)

                # This is vaild if all the knowns use the same offset
                offsets = set()
                for light, (lx, ly) in knowns.items():
                    lay_x, lay_y = positions[light]
                    dx, dy = lx - lay_x, ly - lay_y
                    offsets.add((dx, dy))

                if len(offsets) == 1:
                    dx, dy = list(offsets)[0]

                    lx, ly = positions[target_light]
                    return f'{lx+dx},{ly+dy}'

def part2(s):
    knowns = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    answer = solve_part_2(s, knowns, 2026)

    lib.aoc.give_answer(2026, 6, 2, answer)

INPUT = lib.aoc.get_input(2026, 6)
part1(INPUT)
part2(INPUT)
