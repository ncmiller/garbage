import fileinput
import math
from collections import deque

def parse(lines):
    adjacency = {}
    for l in lines:
        left, right = l.split('-')
        light = int(left)
        neighbors = [int(x) for x in right.split(',')]
        if light not in adjacency:
            adjacency[light] = neighbors
        else:
            adjacency[light] += neighbors

        for n in neighbors:
            if n not in adjacency:
                adjacency[n] = [light]
            else:
                adjacency[n].append(light)
    return adjacency

def get_diag(corner, adjacency, N):
    visited = set()
    diag = []
    to_visit = deque()
    to_visit.append((corner, 0))
    while to_visit:
        light, depth = to_visit.popleft()
        if light in visited:
            continue

        visited.add(light)

        if depth == N:
            diag.append(light)

        for n in adjacency[light]:
            to_visit.append((n, depth+1))

    return diag

def part1(lines):
    adjacency = parse(lines)
    N = int(math.sqrt(len(adjacency)))

    corners = []
    for light,neighbors in adjacency.items():
        if len(neighbors) == 2:
            corners.append(light)

    diags = [
        set(get_diag(corners[0], adjacency, N-1)),
        set(get_diag(corners[1], adjacency, N-1)),
        set(get_diag(corners[2], adjacency, N-1)),
        set(get_diag(corners[3], adjacency, N-1)),
    ]
    # print(diags)

    return list(set.intersection(*diags))[0]

def get_diags(start, adjacency):
    visited = set()
    diags = {} # key: depth of diag, value: list of lights at that diag depth
    to_visit = deque()
    to_visit.append((start, 0))
    diags[0] = [start]
    while to_visit:
        light, depth = to_visit.popleft()
        if light in visited:
            continue

        visited.add(light)
        if depth not in diags:
            diags[depth] = [light]
        else:
            diags[depth].append(light)

        for n in adjacency[light]:
            to_visit.append((n, depth+1))

    return diags

def part2(lines):
    # collect sets of lights on diagonals at all depths in a BFS starting at
    # two non-diagonal corners.
    #
    # Then sweep those two diagonals so they intersect at a single point. Do
    # this for each point in the grid.
    #
    # (0,0): intersect(c1[0], c2[N-1])
    # (0,1): intersect(c1[1], c2[N])
    # (0,2): intersect(c1[2], c2[N+1])
    # ...
    # (0,N-1): intersect(c1[N-1], c2[2N-2]

    # (1,0): intersect(c1[1], c2[N-2])
    # (1,1): intersect(c1[2], c2[N-1])
    # (1,2): intersect(c1[3], c2[N])
    # ...
    # (1,N-1): intersect(c1[N], c2[2N-1]
    #...
    adjacency = parse(lines)
    N = int(math.sqrt(len(adjacency)))
    grid = [[0 for _ in range(N)] for _ in range(N)]

    corners = []
    for light,neighbors in adjacency.items():
        if len(neighbors) == 2:
            corners.append(light)

    c1 = get_diags(corners[0], adjacency)
    c2 = get_diags(corners[1], adjacency)
    c3 = get_diags(corners[2], adjacency)
    c4 = get_diags(corners[3], adjacency)

    # find two corners with oppositely oriented diagonals
    if len(set(c1[N-1]) & set(c2[N-1])) == 1:
        # c1 and c2 work
        pass
    else:
        # c1 and c2 share elements, need to swap c2 and c3
        c2, c3 = c3, c2

    # Flip vertically so it lines up with coordinates in the problem statement
    c1,c2 = c2,c1

    for row in range(N):
        for col in range(N):
            value = set(c1[row+col]) & set(c2[N-1-row+col])
            assert(len(value) == 1)
            value = list(value)[0]
            grid[row][col] = value

    # for row in range(N):
    #     for col in range(N):
    #         print(f"{grid[row][col]:>5}", end="")
    #     print('')

    # 27,4 -> 47,30
    row_offset = 20
    col_offset = 26

    for row in range(N):
        for col in range(N):
            if grid[row][col] == 2026:
                return (row+row_offset,col+col_offset)


lines = list(fileinput.input())
lines = [l[:-1] for l in lines]
print(part1(lines))
print(part2(lines))
