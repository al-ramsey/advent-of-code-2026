from aoc_useful_functions import dict_adder

file = r"[PATH]"
filein = open(file, "r", encoding='UTF-8')
lines = filein.readlines()
filein.close()

lines = [int(line[:-1]) for line in lines]

def vals():
    d = {}
    for l in lines:
        # create dictionary which keeps track of how often each value appears
        d = dict_adder(d, l, 1)

    # sort by number of occurrences
    the_vals = [i[0] for i in sorted(d.items(), key=lambda x: x[1])]

    return the_vals

def part1():
    max_vals = vals()[-3:]
    p = max_vals[0]*max_vals[1]*max_vals[2]
    return p

def part2():
    min_vals = vals()[:3]
    q = min_vals[0]*min_vals[1]*min_vals[2]
    return q

#print(part1())
#print(part2())