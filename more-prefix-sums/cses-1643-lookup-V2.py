n = int(input())
arr = list(map(int, input().split()))
curr, maxi = arr[0], arr[0]

for i in range(1, n):
    curr = max(curr + arr[i], arr[i])
    maxi = max(maxi, curr)
print(maxi)

"""
4
-3 4 -2 5

"""
