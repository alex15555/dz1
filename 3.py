L = []
n = int(input())
for i in range(n):
    L.append(int(input()))

def main(L):
    if not L:
        return None
    x1 = max(L)
    x2 = len(L) - 1 - L[::-1].index(x1)
    return tuple([x1, x2])

print(main(L))

