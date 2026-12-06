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

def part2(s):
    graph = parse_input(s)

    known_positions = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    candidate_positions = {}

    todo = [(1, 47, 30),
            (2, 29, 59),
            (3, 56, 35)]

    def update_candidates(light, x, y):
        for n, dist in lib.graph.all_reachable(graph, light):
            if n in known_positions:
                nx, ny = known_positions[n]
                assert(dist == abs(x-nx) + abs(y-ny))
                continue

            neighbor_pos_cands = set()
            for nx in range(x-dist, x+dist+1):
                rem_dist = dist - abs(x-nx)
                if rem_dist >= 0:
                    neighbor_pos_cands.add((nx, y-rem_dist))
                    neighbor_pos_cands.add((nx, y+rem_dist))

            if n not in candidate_positions:
                candidate_positions[n] = neighbor_pos_cands
            else:
                candidate_positions[n] = candidate_positions[n] & neighbor_pos_cands

    while todo:
        light, x, y = todo.pop()
        update_candidates(light, x, y)
        for light, cands in candidate_positions.items():
            if light not in known_positions and len(cands) == 1:
                x, y = list(cands)[0]
                todo.append((light, x, y))
                known_positions[light] = (x, y)

    x, y = known_positions[2026]

    answer = f'{x},{y}'

    lib.aoc.give_answer(2026, 6, 2, answer)

INPUT = lib.aoc.get_input(2026, 6)
part1(INPUT)
part2(INPUT)
