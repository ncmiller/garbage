import fileinput

def check_instructions(ins, line):
    curr_ins = 0
    for i in range(len(line)):
        generated_c = ins[curr_ins]

        if line[i] != '?':
            if generated_c == '?':
                ins[curr_ins] = line[i]
            elif generated_c != line[i]:
                return False

        curr_ins = (curr_ins + 1) % len(ins)

    # print(ins, line)
    return True

def part1(lines):
    total = 0
    for line in lines:
        if line[-1] == '\n':
            line = line[:-1]

        found_answer = False
        for win_sz in range(1,len(line)):
            instructions = list(line[:win_sz])
            if check_instructions(instructions, line):
                found_answer = True
                total += win_sz
                break

        # if not found in all window sizes, then the instructions must be
        # the full line
        if not found_answer:
            total += len(line)

    return total

def part2(lines):
    barcode = "".join([l[:-1] for l in lines])
    return part1([barcode])

lines = list(fileinput.input())

# 7798 (too low)
print(part1(lines))

# 19968 (too high)
print(part2(lines))

