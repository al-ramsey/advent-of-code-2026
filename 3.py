from aoc_useful_functions import flip

file = r"[PATH]"
filein = open(file, "r", encoding='UTF-8')
lines = filein.readlines()
filein.close()

lines = [l[:-1] for l in lines]

def part1(lines):
    squares = 0
    line_count = -1

    # this is a really evil solution sorry
    for l in lines:
        line_count += 1
        char_count = -1

        for char in l:
            char_count += 1

            if char == "#":
                # we now check if char is the top left corner of any square
                new_char_count = 0

                for c in l[char_count+1:]:
                    new_char_count += 1
                    if c == "#":
                        # we've found a potential top right of a square
                        try:
                            bottom_left = lines[new_char_count+line_count][char_count]
                        except IndexError:
                            # if the bottom left of the potential square is out of index, there is definitely no square
                            continue

                        if bottom_left == "#" and lines[new_char_count+line_count][new_char_count+char_count] == "#":
                            # if we have a bottom left and a bottom right then we have the full square
                            squares += 1
                        else:
                            continue
                    else:
                        continue
            else:
                continue

    return squares

#print(part1(lines))

def count_sqs(square):
    # find squares on the boundary of the grid `square`
    sq_count = 0

    if len(square) == 2:
        if square == ["##", "##"]:
            return 1
        else:
            return 0

    # remove cases where one of the sides is empty
    elif "#" not in square[0]:
        return 0

    elif "#" not in square[-1]:
        return 0

    elif "#" not in flip(square)[0]:
        return 0

    elif "#" not in flip(square)[-1]:
        return 0

    else:
        i = -1
        for s in square[0]:
            i += 1

            if s == "#":
                # corners of rotated square
                if [square[i][-1], square[-1-i][0], square[-1][-1-i]] == ["#", "#", "#"]:
                    sq_count += 1
                    # remove the top left corner so you don't double count it
                    # (it can contribute to at most one square on the boundary so this doesn't kill other squares)
                    square[0] = square[0][:i] + "." + square[0][i+1:]

                else:
                    continue

            else:
                continue

        return sq_count

def n_squares(grid, n):
    # create list of all square subgrids of size n
    l = [[g[i:i+n] for g in grid[j:j+n]] for i in range(len(grid)-n+1) for j in range(len(grid)-n+1)]
    return l

def part2(lines):
    count = 0

    # start at 2 since 1x1 squares don't count
    for k in range(2, min(len(lines), len(lines[0]))+1):
        nsq = n_squares(lines, k)

        for s in nsq:
            count += count_sqs(s)

    return count

#print(part2(lines))