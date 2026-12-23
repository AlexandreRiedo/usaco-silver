for _ in range(int(input())):
    n, q = map(int, input().split())
    r = [tuple(int(x) for x in input().split()) for _ in range(n)]

    for _ in range(q):
        hs, ws, hb, wb = map(int, input().split())
        print(sum(h * w for h, w in r if hs < h < hb and ws < w < wb))
