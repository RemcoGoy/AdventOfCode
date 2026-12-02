with open("./input.txt", "r") as input_file:
    lines = [int(line.replace("\n", "")) for line in input_file]

n_map = {}

for n in lines:
    if n not in n_map:
        n_map[n] = 0
    n_map[n] += 1

ordered_map = dict(sorted(n_map.items(), key=lambda item: item[1], reverse=False))   
most_common = list(ordered_map.keys())[:3]

total = 1
for n in most_common:
    total *= n

print(total)