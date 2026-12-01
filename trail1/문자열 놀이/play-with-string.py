S, Q = input().split()
Q = int(Q)
S = list(S)

for _ in range(Q):
    N = list(input().split())
    a = N[1]
    b = N[2]
    if N[0] == str(1):
        S[int(a)-1], S[int(b)-1] = S[int(b)-1],S[int(a)-1]
        
    elif N[0] == str(2):
        for i in range(len(S)):
            if S[i] == a:
                S[i] = b
    print(*S,sep="")