from collections import Counter

with open("./input.txt", "r") as input_file:
    program = input_file.read().strip()

path_list = ['r', 'o', 'y', 'g', 'b', 'v']
n = len(path_list)


def distance(idx, next_idx):
    return (next_idx - idx) % n or n


def solve(program, start='r'):
    counts = Counter(program)
    idx = path_list.index(start)
    travelled = 0

    for _ in range(len(program)):
        # Pick the remaining color that moves the robot the furthest
        next_idx = max(
            (path_list.index(c) for c in counts if counts[c] > 0),
            key=lambda j: distance(idx, j),
        )
        travelled += distance(idx, next_idx)
        counts[path_list[next_idx]] -= 1
        idx = next_idx

    return travelled


if __name__ == "__main__":
    for example, expected in [("rybryb", 32), ("vrvbvg", 33), ("groovyyoyo", 55),
                              ("roygbvroygbvroygbv", 103)]:
        assert solve(example) == expected, (example, solve(example), expected)
    print(solve(program))
