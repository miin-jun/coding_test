N = input()

ee, eb = 0, 0
for i in range(len(N) - 1):
    if N[i:i+2] == 'ee':
        ee += 1
    elif N[i:i+2] =='eb':
        eb += 1
print(ee, eb)
