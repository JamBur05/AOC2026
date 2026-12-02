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



## DAY 1 CALCULATION

instructions = new
distance = 0
last = ''
checkpoints = ['r', 'o', 'y', 'g', 'b', 'v']

for i in range(len(instructions)):
    #print(f"cur = {instructions[i]}")
    
    if i == 0:
        last = 'r'
    else:
        last = instructions[i - 1]

    # If the same
    if instructions[i] == last:
        #print(f"Moving 6")
        distance += 6
        continue
    else:
        cur_pos = checkpoints.index(instructions[i]) + 1 
        last_pos = checkpoints.index(last) + 1
        #print(f"{cur_pos}, {last_pos}")

        if cur_pos == last_pos - 1:
            distance += 5
        elif cur_pos < last_pos:
            #print(f"Moving 1: {last_pos - (last_pos - cur_pos)}")
            d_end = 6 - last_pos
            distance += cur_pos + d_end
        else:
            #print(f"Moving 2: {cur_pos - last_pos}")
            distance += cur_pos - last_pos

print(distance)
# 5577 too low