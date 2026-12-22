from itertools import islice

n = int(input())
a = list(map(int, input().split()))
q = int(input())

b = [sum(islice(a, l, r + 1)) for l in range(n) for r in range(l, n)]

for _ in range(q):
    l, r = (int(x) - 1 for x in input().split())
    print(sum(islice(b, l, r + 1)))
