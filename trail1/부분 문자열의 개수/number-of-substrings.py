A = input()
B = input()

cnt = 0
for i in range(len(A) - len(B)+1):
    if B in A[i: i+len(B)]:
        cnt += 1
    else:
        continue
print(cnt)
