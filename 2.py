file = r"[PATH]"
filein = open(file, "r", encoding='UTF-8')
lines = filein.readlines()
filein.close()

pattern = "roygbv"
l = list(pattern)

def move(instruction, l, start):
    d = l.index(instruction) - l.index(start)

    if d <= 0:
        d += len(l)

    return d

def day1(line, l):
    count = 0
    # keep track of original position
    old = l[0]

    for char in line:
        count += move(char, l, old)
        old = char

    return count

def rearrange(line, l):
    line = list(line)
    # order l by max distance
    l = [l[0]] + l[1:][::-1]
    line = sorted(line, key=lambda x : l.index(x))

    return line

def day2(line, l):
    return day1(rearrange(line, l), l)

line = lines[0][:-1]
#print(day1(line, l))
#print(day2(line, l))
