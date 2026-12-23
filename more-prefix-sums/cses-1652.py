import itertools

from rich import print as rprint

n, q = map(int, input().split())

forest = []
for _ in range(n):
    forest.append([*input()])

pre = list(itertools.accumulate((x == "*" for row in forest for x in row), initial=0))

rprint(f"{pre=}")
for idx in range(n):
    rprint(*pre[1 + n * idx : 1 + n * (idx + 1)])

for _ in range(q):
    y1, x1, y2, x2 = (int(x) - 1 for x in input().split())
    ans = 0

    for idx_row in range(y1, y2 + 1):
        r = pre[n * idx_row + 1 + x2]
        l = pre[n * idx_row + x1]
        ans += r - l

    # print(ans)
    rprint(f"{ans=}")

"""
Hint 1. In 1D, pre[i] answers one specific question: 
how many trees are there from the start up to i? 
Every range is then built from ranges that begin at the start. 
Your flattened array keeps that 1D meaning, where "up to here" 
follows reading order. 
What would "from the start up to here" mean as a shape in a grid, 
if "here" is a cell $(y, x)$?
"""
