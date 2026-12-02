with open("./input.txt", "r") as input_file:
    lines = next([c for c in line.replace("\n", "")] for line in input_file)

path_list = ['r', 'o', 'y', 'g', 'b', 'v']
pos = 'r'
idx = path_list.index(pos)

travelled = 0

for x in lines:
    next_idx = path_list.index(x)

    print(idx)
    print(next_idx)

    if next_idx > idx:
        travelled += next_idx - idx
    elif next_idx == idx:
        travelled += len(path_list)
    else:
        travelled += len(path_list) - abs(idx - next_idx)

    idx = next_idx

print(travelled)
