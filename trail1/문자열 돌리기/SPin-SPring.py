N = input()
print(N)
for _ in range(len(N)):
    N = N[-1] + N[:-1]
    print(N)