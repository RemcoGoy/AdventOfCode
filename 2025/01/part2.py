input_file = open("./input.txt", "r")

lines = [line.replace("\n", "") for line in input_file.readlines()]

current_state = 50
period = 100
dir_clock = "R"
answer = 0

for line in lines:
    dir = line[0]
    val = int(line[1:])

    if dir != dir_clock:
        current_state = (period - current_state) % period
        dir_clock = dir

    current_state += val

    answer += current_state // period
    current_state = current_state % period

print(answer)

input_file.close()
