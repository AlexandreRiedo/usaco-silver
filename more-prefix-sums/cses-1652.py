n, q = map(int, input().split())

forest = []
for _ in range(n):
    forest.append([*input()])

pre = [[0 for _ in range(n + 1)]]
for y in range(1, n + 1):
    row = [0]
    for x in range(1, n + 1):
        score = (forest[y - 1][x - 1] == "*") + row[x - 1]
        row.append(score)

    for x in range(1, n + 1):
        row[x] += pre[y - 1][x]
    pre.append(row)


for _ in range(q):
    y1, x1, y2, x2 = (int(x) for x in input().split())

    base = pre[y2][x2]
    top_left = pre[y1 - 1][x1 - 1]
    left = pre[y2][x1 - 1] - top_left
    top = pre[y1 - 1][x2] - top_left

    ans = base - (top_left + left + top)
    print(ans)

"""
Hint 1. In 1D, pre[i] answers one specific question: 
how many trees are there from the start up to i? 
Every range is then built from ranges that begin at the start. 
Your flattened array keeps that 1D meaning, where "up to here" 
follows reading order. 
What would "from the start up to here" mean as a shape in a grid, 
if "here" is a cell (y, x)?
"""
