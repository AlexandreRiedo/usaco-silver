import itertools

# from rich import print as rprint

n, q = map(int, input().split())

forest = []
for _ in range(n):
    forest.append([*input()])

pre = [
    list(itertools.accumulate((1 if x == "*" else 0 for x in row), initial=0))
    for row in forest
]
# rprint(f"{pre=}")

for _ in range(q):
    y1, x1, y2, x2 = (int(x) - 1 for x in input().split())

    ans = 0
    for row in itertools.islice(pre, y1, y2 + 1):
        ans += row[x2 + 1] - row[x1]
    # rprint(f"{ans=}")
    print(ans)
