N = list(input())

for i in range(len(N)):
    if N[i] == "e":
        N.pop(i)
        break

print(*N,sep="")