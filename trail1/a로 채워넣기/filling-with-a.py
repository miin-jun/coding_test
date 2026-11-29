N_str = input()
N = list(N_str)


N[1] , N[len(N)-2] = "a", "a"
print("".join(N))