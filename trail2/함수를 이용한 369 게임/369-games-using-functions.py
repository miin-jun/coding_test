a, b = map(int, input().split())

# Please write your code here.
# 3의 배수
def three(i):
    if i % 3 ==0:
        return True
    else:
        return False
# 3,6,9
def number(i):
    if "3" in str(i) or "6" in str(i) or "9" in str(i):
        return True
    else:
        return False

cnt = 0
for i in range(a,b+1):
    
    if number(i)  or three(i) :
        cnt +=1
    else:
        continue
print(cnt)
        