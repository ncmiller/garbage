from collections import Counter
import fileinput

def part1(lines):
    counts = Counter(lines)
    top = counts.most_common(3)
    return top[0][0] * top[1][0] * top[2][0]

def part2(lines):
    counts = Counter(lines)
    least = counts.most_common()[-3:]
    return least[0][0] * least[1][0] * least[2][0]

lines = list(fileinput.input())
print(part1(list(map(int,lines))))
print(part2(list(map(int,lines))))
