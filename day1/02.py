from collections import Counter

id_list = []

with open("input.txt") as file:
    for x in file:
        id_list.append(x.strip())

count = Counter(id_list)

top_3 = count.most_common()[-2]

print(int((count.most_common()[-1])[0]) * int((count.most_common()[-2])[0]) * int((count.most_common()[-3])[0]))

