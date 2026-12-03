data = []

with open("input.txt") as file:
    for x in file:
        line = []
        x = x.strip()
        for a in x:
            line.append(a)
        data.append(line)

count = 0

for row in range(len(data)):
    c_row = data[row]
    for column in range(len(c_row)):
        c_col = data[row][column]
        # If tree found
        dist = 0
        if c_col == '#':
            for x in range(column + 1, len(c_row)):
                if data[row][x] == '#':
                    dist = x - column
                    new_r = row + dist
                    new_c = column + dist
                    if new_r < len(data) and new_c < len(c_row):
                        if data[new_r][column] == '#' and data[new_r][x] == '#':
                            count += 1
print(count)
