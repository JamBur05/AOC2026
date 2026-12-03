data = []

with open("input.txt") as file:
    for x in file:
        line = []
        x = x.strip()
        for a in x:
            line.append(a)
        data.append(line)

count = 0

# for row in range(len(data)):
#     c_row = data[row]
#     for column in range(len(c_row)):
#         c_col = data[row][column]
#         # If tree found
#         dist_1 = 0
#         dist_2 = 0
#         dist_3 = 0
#         if c_col == '#':
#             for x in range(column + 1, len(c_row)):
#                 if data[row][x] == '#':
#                     dist_1 = x - column
#                     for y in range(row + 1, len(data)):
#                         dist_2 = y - row
#                         if data[y][x] == '#' and dist_1 == dist_2:
#                             for z in range(row + 1, len(data)):
#                                 dist_3 = z - row
#                                 if data[z][column] == '#' and dist_3 == dist_1:
#                                     count += 1

for row in range(len(data)):
    c_row = data[row]
    for column in range(len(c_row)):
        c_col = data[row][column]
        # If tree found
        dist = 0
        dist_2 = 0
        dist_3 = 0
        if c_col == '#':
            for x in range(column + 1, len(c_row)):
                if data[row][x] == '#':
                    dist = x - column
                    new_r = row + dist
                    new_c = column + dist
                    if new_r < len(data) and new_c < len(c_row):
                        if data[new_r][new_c] == '#' and data[new_r][x] == '#':
                            count += 1
print(count)

# 387