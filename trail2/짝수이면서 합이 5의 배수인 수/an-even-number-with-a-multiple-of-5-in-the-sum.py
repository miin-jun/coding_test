n = int(input())

# Please write your code here.

def correct(a):
    if a % 2 ==0 and ((a//10) + (a % 10)) % 5 ==0:
        print("Yes")
    else:
        print("No")

correct(n)