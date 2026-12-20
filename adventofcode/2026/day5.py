import sys

old_recursion_limit = sys.getrecursionlimit()
new_recursion_limit = 5000
sys.setrecursionlimit(new_recursion_limit)
print('changed recursion limit from {} to {}'.format(
    old_recursion_limit, new_recursion_limit))

# Sample
# operations = [
#     lambda n: n*10 + 9, # [9]
#     lambda n: n * 9, # [*9]
#     lambda n: n // 2, # [/2]
#     lambda n: int(str(n).replace('1', '9')), # [1->9]
#     lambda n: int("{0:o}".format(n)), # [oct]
#     lambda n: 0 if n < 10 else int(str(n)[:-1]), # [bksp]
# ]
# op_valid = [
#     lambda n: n <= 999, # [9]
#     lambda n: n <= 1111, # [*9]
#     lambda n: True, # [/2]
#     lambda n: '1' in str(n), # [1->9]
#     lambda n: n <= 4095, # [oct]
#     lambda n: True, # [bksp]
# ]

# Input
operations = [
    lambda n: int(str(n).replace('0', '3')), # [0->3]
    lambda n: n // 2, # [/2]
    lambda n: n*10 + 9, # [9]
    lambda n: 0 if n < 10 else int(str(n)[:-1]), # [bksp]
    lambda n: int("{0:o}".format(n)), # [oct]
    lambda n: n * 5, # [*5]
    lambda n: int(str(n).replace('1', '9')), # [1->9]
    lambda n: n*10 + 4, # [4]
    lambda n: n * 7, # [*7]
]
op_valid = [
    lambda n: '0' in str(n), # [0->3]
    lambda n: True, # [/2]
    lambda n: n <= 999, # [9]
    lambda n: True, # [bksp]
    lambda n: n <= 4095, # [oct]
    lambda n: n < 2000, # [*5]
    lambda n: '1' in str(n), # [1->9]
    lambda n: n <= 999, # [4]
    lambda n: n <= 1428, # [*7]
]

def part1():
    unique = set()
    max_ops = len(operations)

    for i in range(max_ops):
        unique.add(operations[i](0))

    for i in range(max_ops):
        for j in range(max_ops):
            unique.add(operations[j](operations[i](0)))

    for i in range(max_ops):
        for j in range(max_ops):
            for k in range(max_ops):
                unique.add(operations[k](operations[j](operations[i](0))))

    total = 0
    for num in unique:
        # print(num)
        total += num

    return total

def apply_op(n, unique, depth=0):
    for i in range(len(operations)):
        if op_valid[i](n):
            new_n = operations[i](n)
            if new_n in unique:
                continue

            unique.add(new_n)
            # print('add', new_n, 'depth', depth)

            apply_op(new_n, unique, depth+1)

# 9491404 (too low)
def part2():
    # any number of button presses, but limited to 4 digits

    # may need to be able to work backward: given a number, find the sequence
    # of button presses

    # brute force: try all combinations up to a pre-defined max num ops (e.g. 10)
    #  --> too many, even with 10, it's over 3 billion

    # some operations will do nothing
    #    [0->3]: no 0s
    #    [/2]: 0
    #    [9]: 4 digits
    #    [bksp]: 0
    #    [oct]: 0 or > 4095
    #    [*5]: 0 or >= 2000
    #    [1-9]: no 1s
    #    [4]: 4 digits
    #    [*7]: 0 or >= 1429
    #    (any op): if the result is already in the set

    # idea: recursion, given n, recurse on all valid ops and add to set
    unique = set()
    n = 0
    apply_op(n, unique)

    total = 0
    for num in unique:
        # print(num)
        total += num

    return total


print(part1())
print(part2())
