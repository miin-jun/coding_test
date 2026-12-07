n = int(input())

# Please write your code here.

def square(a):
    cnt = 1
    # 1부터 9까지만
    for _ in range(a):
        for _ in range(a):
            print(cnt, end=" ")
            cnt += 1
            if cnt > 9:
                cnt = 1
        print()

square(n)
            

            

        