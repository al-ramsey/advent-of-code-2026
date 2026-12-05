file = r"[PATH]"
filein = open(file, "r", encoding='UTF-8')
lines = filein.readlines()
filein.close()
line = lines[0][:-1]

buttons = line.split(" ")

def app(a, val):
    return int(str(val) + str(a))

def mul(a, val):
    return int(a*val)

def div(a, val):
    return int(val/a)

def rep(a, b, val):
    return int(str(val).replace(str(a), str(b)))

def bks(val):
    if len(str(val)) == 1:
        return 0

    else:
        return int(str(val)[:-1])

def press(b, display):
    if "*" in b:
        return mul(int(b[2:b.index("]")]), display)

    elif "/" in b:
        return div(int(b[2:b.index("]")]), display)
                
    elif "-" in b:
        return rep(int(b[1:b.index("-")]), int(b[b.index(">")+1:-1]), display)
                
    elif "oct" in b:
        return int(oct(display)[2:]) 
                
    elif "bks" in b:
        return bks(display)
                
    else:
        return app(int(b[1:-1]), display)

def safely_press(b, display):
    if press(b, display) < 10000:
        return press(b, display)
    else:
        return display

def part1(buttons):

    # unnecessary for my input but allows for case where all buttons change 0
    # (adding an identity button)
    buttons.append("[*1]")
    # find all sequences of 3 buttons
    combs = [[buttons[i], buttons[j], buttons[k]] for i in range(len(buttons)) for j in range(len(buttons)) for k in range(len(buttons))]

    possible_vals = []

    display = 0
    for c in combs:
        for b in c:
            display = press(b, display)

        possible_vals.append(display)
        display = 0

    # remove duplicates and sort
    possible_vals = sorted(list(set(possible_vals)))

    return sum(possible_vals)

#print(part1(buttons))

def part2(buttons):
    buttons.append("[*1]")
    old_press = [0]
    new_press = sorted(list(set([safely_press(b, 0) for b in buttons])))

    while old_press != new_press: 
        old_press = new_press
        new_press = sorted(list(set([safely_press(b, dis) for b in buttons for dis in old_press])))

    return sum(new_press)

#print(part2(buttons))