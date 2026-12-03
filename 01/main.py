from collections import defaultdict

with open("example.txt") as file:
    example = [int(line) for line in file]

with open("puzzle.txt") as file:
    puzzle = [int(line) for line in file]

def main(puzzle, part=1):
    counter = defaultdict(int)
    for x in puzzle:
        counter[x] += 1

    result = sorted(list(counter.keys()), key= lambda item : counter[item], reverse=True)
    if (part == 1):
        return result[0] * result[1] * result[2]
    else:
        return result[-1] * result[-2] * result[-3]

print("Part 1 (example): " + str(main(example)))
print("Part 2 (example): " + str(main(example, part=2)))
print("Part 1: " + str(main(puzzle)))
print("Part 2: " + str(main(puzzle, part=2)))