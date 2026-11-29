A , B = input().split()

A_list =list(A)
B_list =list(B)

B_list[0:2] = A_list[0:2]
print("".join(B_list))