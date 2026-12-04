file = r"[PATH]"
filein = open(file, "r", encoding='UTF-8')
lines = filein.readlines()
filein.close()

lines = [l[:-1] for l in lines]

def min_period(l):
    for i in range(1, len(l)+1):
        isets = [l[j::i] for j in range(i)]
        # remove duplicates
        setisets = [set(j) for j in isets]
        good = True

        for s in setisets:
            if len(s) == 1:
                continue
            elif len(s) == 2 and "?" in s:
                continue
            else:
                good = False
                break

        if good:
            return len(isets)

    return None

def part1(lines):

    sum = 0
    for l in lines:
        sum += min_period(l)

    return sum

def part2(lines):
    big_s = ""
    for line in lines:
        big_s += line

    return min_period(big_s)

#print(part1(lines))
#print(part2(lines))