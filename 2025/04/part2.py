input_file = open("./input.txt", "r")

lines = [[c for c in line.replace("\n", "")] for line in input_file.readlines()]


def pprint(matrix):
    s = [[str(e) for e in row] for row in matrix]
    lens = [max(map(len, col)) for col in zip(*s)]
    fmt = "".join("{{:{}}}".format(x) for x in lens)
    table = [fmt.format(*row) for row in s]
    print("\n".join(table))


def check_neighbors(x: int, y: int) -> int:
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    n_neighbors = 0
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(lines) and 0 <= ny < len(lines[0]):
            if lines[nx][ny] == "@":
                n_neighbors += 1

    return n_neighbors


iter = 0
answer = 0

while True:
    to_remove = []

    for x, line in enumerate(lines):
        for y, cell in enumerate(line):
            if cell == "@":
                n = check_neighbors(x, y)
                if n < 4:
                    answer += 1
                    to_remove.append((x, y))

    for x, y in to_remove:
        lines[x][y] = "x"

    iter += 1
    if len(to_remove) == 0:
        print("Stopping condition reached.")
        break

print(answer)
input_file.close()
