import itertools
from math import inf

n = int(input())
arr = list(map(int, input().split()))
pre = list(itertools.accumulate(arr))

ans = -inf
run = 0

for r in pre:
    ans = max(r - run, ans)
    run = min(run, r)

print(ans)
