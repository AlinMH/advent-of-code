import os

INPUT_FILE = os.path.join(os.path.dirname(__file__), "input.txt")


def read_input() -> list[list[str]]:
    with open(INPUT_FILE, "r") as f:
        lines = f.readlines()
        return [list(line.strip("\n")) for line in lines]


def solution(matrix: list[list[str]]) -> tuple[int, int]:
    rows = len(matrix)
    cols = len(matrix[0])
    total_axis_aligned = 0
    total_squares = 0

    # Iterate through every possible top-most corner (r, c)
    for r in range(rows - 1):
        for c in range(cols - 1):
            if matrix[r][c] != "#":
                continue

            for dr in range(rows - 1 - r):
                if c - dr < 0:
                    break

                max_dc = min(cols - 1 - c, rows - 1 - r - dr)

                for dc in range(1, max_dc + 1):
                    if (
                        matrix[r + dr][c + dc] == "#"
                        and matrix[r + dr + dc][c + dc - dr] == "#"
                        and matrix[r + dc][c - dr] == "#"
                    ):
                        total_squares += 1
                        if dr == 0:
                            total_axis_aligned += 1

    return total_axis_aligned, total_squares


if __name__ == "__main__":
    part1, part2 = solution(read_input())
    print("PART1:", part1)
    print("PART2:", part2)
