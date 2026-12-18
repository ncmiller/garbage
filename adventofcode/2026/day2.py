import fileinput

def part1(line):
    dists = {
        'r': {'r':6,'o':1,'y':2,'g':3,'b':4,'v':5},
        'o': {'r':5,'o':6,'y':1,'g':2,'b':3,'v':4},
        'y': {'r':4,'o':5,'y':6,'g':1,'b':2,'v':3},
        'g': {'r':3,'o':4,'y':5,'g':6,'b':1,'v':2},
        'b': {'r':2,'o':3,'y':4,'g':5,'b':6,'v':1},
        'v': {'r':1,'o':2,'y':3,'g':4,'b':5,'v':6}
    }

    curr = 'r'
    total = 0

    for c in line:
        total += dists[curr][c]
        curr = c

    return total

def part2(line):
    counts = {
        'r': 0,
        'o': 0,
        'y': 0,
        'g': 0,
        'b': 0,
        'v': 0
    }

    for c in line:
        counts[c] += 1

    new_line = 'r'*counts['r'] + 'v'*counts['v'] + 'b'*counts['b'] + 'g'*counts['g'] + 'y'*counts['y'] + 'o'*counts['o']
    # print(new_line)
    return part1(new_line)


lines = list(fileinput.input())
print(part1(lines[0][:-1]))
print(part2(lines[0][:-1]))
