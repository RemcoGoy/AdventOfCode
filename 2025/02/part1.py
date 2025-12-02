input_file = open("./input.txt", "r")

items = input_file.readlines()[0].replace("\n", "").split(",")

answer = 0


def check_repeated(n: int):
    n_str = str(n)
    if len(n_str) % 2 != 0:
        return False

    first_half = n_str[: len(n_str) // 2]
    second_half = n_str[len(n_str) // 2 :]

    if first_half == second_half:
        return True

    return False


for item in items:
    i1, i2 = map(int, item.split("-"))
    for i in range(i1, i2 + 1):
        if check_repeated(i):
            answer += i

print(answer)

input_file.close()
