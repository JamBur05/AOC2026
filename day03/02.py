data = []

with open("input.txt") as file:
    for x in file:
        line = []
        x = x.strip()
        for a in x:
            line.append(a)
        data.append(line)

count = 0
trees = []

# Add all trees to list
for row in range(len(data)):
    c_row = data[row]
    for column in range(len(c_row)):
        cur = data[row][column]
        if cur == '#':
            trees.append((row, column))

tree_set = set(trees)

for i in range(len(trees)):
    for y in range(i + 1, len(trees)):
        dr = trees[i][0] - trees[y][0]
        dc = trees[i][1] - trees[y][1]

        nc1 = (trees[i][0] + dc, trees[i][1] - dr)
        nc2 = (trees[y][0] + dc, trees[y][1] - dr)

        if nc1 in tree_set and nc2 in tree_set:
            count += 1

print(count//2)