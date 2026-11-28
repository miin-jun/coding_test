n = int(input())

arr = []
for _ in range(n):
    arr.append(input())

print(*arr, sep="")
