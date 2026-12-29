task_input = """.##..
.##.#
.....
#.##.
..##.
"""
tree_pos = []

y = 1
x = 1
for value, tree in  enumerate(task_input):
    pos = (x, y)
    if "\n" in tree:
        y += 1
        x = 0

    if '#' in tree:
        tree_pos.append(pos)
    x += 1
print(tree_pos)

# if 1,1 
# -> possible 
# 1,1 - [ (2,1), (1,2), (2,2)] n = 1
# 1,1 - [ (3,1), (1,3), (3,2)] n = 2
# 1,1 - [ (x+n,1), (1,y+n), (x+n,2)] n = n

## (x,y) --> (x+n, y) / (x+n, y+n) / (x, y+n)

x = 0
y = 1
max_x = 0
max_y = 0
for value, tree in  enumerate(task_input):
    if max_x < x:
        max_x = x
    if max_y < y:
        max_y = y
    x += 1
    if "\n" in tree:
        y += 1
        x = 0

cnt_square = 0
for tp in tree_pos:
    x_pos, y_pos = tp
    for n in range(max_x+1):
        # print(f"n before: {n}")
        n += 1
        # print(f"n after: {n}")
        if (x_pos+n, y_pos) and (x_pos, y_pos+n) and (x_pos+n, y_pos+n) in tree_pos:
            print(x_pos+n, y_pos)
            print(x_pos, y_pos+n)
            print(x_pos+n, y_pos+n)
            cnt_square+=1

print(f"cnt_square: {cnt_square}")

