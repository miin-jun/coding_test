n = int(input())
arr = list(map(int, input().split()))

# Please write your code here.

def even_number(number):
    for i in range(n):
        if number[i] % 2 ==0:
            number[i] = number[i]//2
    for b in range(n):
        print(number[b] , end=" ")
    

even_number(arr)