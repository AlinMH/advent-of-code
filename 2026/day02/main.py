import os

waypoints = "roygbv"
INPUT_FILE = os.path.join(os.path.dirname(__file__), "input.txt")

custom_sort_dict = {
    "r": 0,
    "v": 1,
    "b": 2,
    "g": 3,
    "y": 4,
    "o": 5,
}


def read_input() -> list[str]:
    with open(INPUT_FILE, "r") as f:
        lines = f.readlines()
        return list(lines[0].strip("\n"))


def part1(program: list[str]) -> int:
    total = 0
    i = 0
    l = len(waypoints)

    while program:
        cp = program.pop(0)

        while True:
            total += 1

            if i != l - 1:
                i += 1
            else:
                i = 0

            if cp == waypoints[i]:
                break

    return total


def part2(program: list[str]) -> int:
    return part1(sorted(program, key=lambda x: custom_sort_dict[x]))


if __name__ == "__main__":
    print("PART1: ", part1(read_input()))
    print("PART2: ", part2(read_input()))
