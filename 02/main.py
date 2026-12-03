from enum import Enum

example = "obbvb"
example2 = "rybryb"

class Colour(Enum):
    r = 6
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

with open("puzzle.txt") as file:
    puzzle = file.read()

def part_1(puzzle):
    pos = Colour.r.value
    dist = 0

    for c in puzzle:
        target = Colour[c].value
        dist += 6 if target == pos else (target - pos) % 6
        pos = target

    return dist

def part_2(puzzle):
    puzzle = sorted(puzzle, key= lambda c : Colour[c].value, reverse=True)
    return part_1(puzzle)

print("Part 1 (example): " + str(part_1(example)))
print("Part 2 (example): " + str(part_2(example2)))

print("Part 1: " + str(part_1(puzzle)))
print("Part 2: " + str(part_2(puzzle)))