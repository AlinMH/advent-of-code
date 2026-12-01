from collections import Counter
import os

INPUT_FILE = os.path.join(os.path.dirname(__file__), "input.txt")


def read_input() -> list[int]:
    with open(INPUT_FILE, "r") as f:
        lines = f.readlines()
        return [int(line.strip("\n")) for line in lines if line.strip("\n")]


def get_top_3_product(arr: list[int]) -> int:
    c = Counter(arr)
    tups = c.most_common(3)
    return tups[0][0] * tups[1][0] * tups[2][0]


def get_bottom_3_product(arr: list[int]) -> int:
    c = Counter(arr)
    tups = c.most_common()
    return tups[-1][0] * tups[-2][0] * tups[-3][0]


if __name__ == "__main__":
    arr = read_input()

    print("PART1:", get_top_3_product(arr))
    print("PART2:", get_bottom_3_product(arr))
