input_file = open("./input.txt", "r")

lines = [line.replace("\n", "") for line in input_file.readlines()]

current_state = 50
answer = 0

for line in lines:
    dir = line[0]
    val = int(line[1:])

    if dir == "R":
        current_state += val
        current_state %= 100
    elif dir == "L":
        current_state -= val
        current_state %= 100

    if current_state == 0:
        answer += 1

print(answer)

input_file.close()
