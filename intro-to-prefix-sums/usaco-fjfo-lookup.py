from itertools import accumulate
from math import inf

for _ in range(int(input())):
    N, M = map(int, input().split())
    nums = sorted(int(x) % M for x in input().split())
    nums = [a - M for a in nums] + nums + [a + M for a in nums]
    pre = [0] + list(accumulate(nums))
    ans = inf

    if N % 2 == 1:
        for idx_m in range(N // 2, len(nums) - N // 2):
            m = nums[idx_m]
            l = ((N // 2) * m) - (pre[idx_m] - pre[idx_m - N // 2])
            r = (pre[idx_m + 1 + N // 2] - pre[idx_m + 1]) - ((N // 2) * m)
            ans = min(ans, l + r)
    else:
        for idx_m in range(N // 2, 1 + len(nums) - N // 2):
            m = nums[idx_m]
            l = ((N // 2) * m) - (pre[idx_m] - pre[idx_m - N // 2])
            r = (pre[idx_m + N // 2] - pre[idx_m + 1]) - (((N // 2) - 1) * m)
            ans = min(ans, l + r)
    print(ans)


"""
15  12  18  3   8
3   8   12  15  18

3   0   6   3   4 -> abs(a - 12)
"""
