from collections import defaultdict
from math import prod

MAX_SIZE = 1000

for _ in range(int(input())):
    n, q = map(int, input().split())
    r = defaultdict(int)
    for key in (tuple(map(int, input().split())) for _ in range(n)):
        r[key] += prod(key)

    pre = [[0 for _ in range(MAX_SIZE + 1)] for _ in range(MAX_SIZE + 1)]
    for h in range(1, MAX_SIZE + 1):
        for w in range(1, MAX_SIZE + 1):
            pre[h][w] = pre[h - 1][w] + pre[h][w - 1] - pre[h - 1][w - 1]
            if (h, w) in r:
                pre[h][w] += r[(h, w)]

    for _ in range(q):
        hs, ws, hb, wb = map(int, input().split())

        base = pre[hb - 1][wb - 1]
        top_left = pre[hs][ws]
        left = pre[hb - 1][ws]
        top = pre[hs][wb - 1]

        print(base - left - top + top_left)

"""
1
2 1
2 3 
3 2 
1 1 3 4

1
5 5
1 1
2 2
3 3
4 4
5 5
3 3 6 6
2 1 4 5
1 1 2 10
1 1 100 100
1 1 3 3
"""
