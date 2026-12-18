import fileinput

def part1(lines):
    n = len(lines)
    num_squares = 0
    for side in range(n, 0, -1):
        for x in range(0, n - side):
            for y in range(0, n - side):
                if lines[x][y] == '#' and lines[x][y+side] == '#' and lines[x+side][y] == '#' and lines[x+side][y+side] == '#':
                    # print(side,x,y)
                    num_squares += 1
    return num_squares

def part2(lines):
    n = len(lines)
    num_squares = 0
    for side in range(n, 0, -1):
        for x in range(0, n - side + 1):
            for y in range(0, n - side + 1):
                for r in range(side-1):
                    ul = lines[x][y+r]
                    ur = lines[x+r][y+side-1]
                    br = lines[x+side-1][y+side-r-1]
                    bl = lines[x+side-r-1][y]
                    if ul == '#' and ur == '#' and br == '#' and bl == '#':
                        # print(side,x,y,r)
                        num_squares += 1
    return num_squares

lines = list(fileinput.input())
print(part1(lines))
print(part2(lines))
