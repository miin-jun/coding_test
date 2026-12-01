N = list(input())

while len(N) >1:
    number = int(input())
    if number >= len(N):
        N.pop()
    else:
        N.pop(number)
    print(*N, sep="")

