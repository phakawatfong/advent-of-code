
from math import sqrt

task_input = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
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

cnt_square_normal = 0
for tp in tree_pos:
    x_pos, y_pos = tp
    for n in range(max_x+1):
        # print(f"n before: {n}")
        n += 1
        # print(f"n after: {n}")
        if (x_pos+n, y_pos) in tree_pos and (x_pos, y_pos+n) in tree_pos and (x_pos+n, y_pos+n) in tree_pos:
            # print(f"map_pos: {tp} to")
            print(x_pos+n, y_pos)
            print(x_pos, y_pos+n)
            print(x_pos+n, y_pos+n)
            cnt_square_normal+=1

print(f"cnt_square_normal: {cnt_square_normal}")

# (3,1) / [(1,4) ,(7,4), (4,7)]
"""
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""


# (2,1) / [(5,2), (1,4), (4,5)]
"""
.#...
....#
.....
#....
...#.
"""

# (5,1) / [(1,3), (7,5), (3,7)]
"""
....#..
.......
#......
.......
......#
.......
..#....
"""

# find 90deg 
cnt_square_rotate = 0
for tp in tree_pos:
    x_pos, y_pos = tp
    for n in range(max_x+1):
        # print(f"n before: {n}")
        n += 1
        # print(f"n after: {n}")
        if (x_pos - n, y_pos+n) in tree_pos and (x_pos+n, y_pos+n) in tree_pos and (x_pos, y_pos+(2*n)) in tree_pos:
            # print(f"map_pos: {tp} to")
            print(x_pos+n, y_pos)
            print(x_pos, y_pos+n)
            print(x_pos+n, y_pos+n)
            cnt_square_rotate+=1

print(f"cnt_square_rotate: {cnt_square_rotate}")
print("total")
print(cnt_square_rotate+cnt_square_normal)


cnt_square_rotate = 0