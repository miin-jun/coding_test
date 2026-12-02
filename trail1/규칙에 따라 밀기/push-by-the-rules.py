A = input()
order = input()


for str in order:
    if str == "L":
        A = A[1:] + A[0]

    elif str == "R":
        A = A[-1]+A[:-1]

print(A)