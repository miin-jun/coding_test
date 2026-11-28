N = int(input())

arr1 = list(map(int,input().split()))

result = "".join(map(str,arr1))

for i in range(0,len(result),5):
    print(result[i:i+5])