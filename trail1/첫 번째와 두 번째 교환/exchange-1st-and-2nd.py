A = list(input())

first = A[0]
second = A[1]

for i,j in enumerate(A):
    if j == first:
        A[i] = second
    elif j == second:
        A[i]= first
    

print("".join(A))