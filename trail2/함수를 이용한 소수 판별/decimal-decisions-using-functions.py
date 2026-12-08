a, b = map(int, input().split())

# Please write your code here.

def prime_number(i):
    if i < 2:
        return False
    for k in range(2,int(i**0.5) +1):
        if i % k == 0:
            return False
    
    return True


sum = 0
for i in range(a,b+1):
    if prime_number(i):
        sum += i
    else:
        continue
print(sum)

