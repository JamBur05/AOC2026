# Day 2

instructions = []

with open("input.txt") as file:
    for x in file:
        for a in x:
            instructions.append(a)

distance = 0
last = ''
checkpoints = ['r', 'v', 'b', 'g', 'y', 'o']

new = []
dict = {}

# build dictionary of all instructions
for x in instructions:
    if x not in dict:
        dict[x] = 1
    else:
        dict[x] += 1

for x in checkpoints:
    if x in dict:
        val = dict[x]
        for i in range(val):
            new.append(x)
            print(x, end='')