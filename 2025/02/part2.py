input_file = open("./input.txt", "r")

items = input_file.readlines()[0].replace("\n", "").split(",")

answer = 0


def check_repeated(n: int) -> bool:
    n_str = str(n)

    # print("Checking:", n_str)

    for i in range(1, len(n_str)):
        if len(n_str) % i == 0:
            repeats = len(n_str) // i
            if n_str[:i] * repeats == n_str:
                # print("Repeated pattern found:", n_str[:i], "in ", n_str)
                return True

    # print("No repeated pattern found")
    return False


for item in items:
    i1, i2 = map(int, item.split("-"))
    for i in range(i1, i2 + 1):
        if check_repeated(i):
            answer += i

print(answer)

input_file.close()
