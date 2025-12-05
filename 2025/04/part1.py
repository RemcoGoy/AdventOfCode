input_file = open("./sample.txt", "r")

lines = [line.replace("\n", "") for line in input_file.readlines()]


def check_neighbors(x: int, y: int) -> int:
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]
    n_neighbors = 0
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(lines) and 0 <= ny < len(lines[0]):
            if lines[nx][ny] == "@":
                n_neighbors += 1

    return n_neighbors


answer = 0
for x, line in enumerate(lines):
    for y, cell in enumerate(line):
        if cell == "@":
            n = check_neighbors(x, y)
            if n < 4:
                answer += 1

print(answer)
input_file.close()
