import itertools
from math import inf

n = int(input())
arr = list(map(int, input().split()))
pre = list(itertools.accumulate(arr, initial=0))

ans = max(arr)
b, s = -inf, inf

for idx, a in enumerate(pre):
    b = max(b, a)

    if a < s:
        b = a
        s = a
    else:
        ans = max(ans, b - s)

print(ans)

# TODO: Digest the proper solutions instead of my shitty one
