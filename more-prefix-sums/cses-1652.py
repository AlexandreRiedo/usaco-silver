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
