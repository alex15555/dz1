L = []
n = int(input())
for i in range(n):
    L.append(int(input()))

def main(L):
    delta = []
    for i in range(len(L)-1):
        delta.append(L[i+1] - L[i])
    return delta

print(main(L))

