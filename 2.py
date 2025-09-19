def main(L):
    return L[::-1]

L = []
n = int(input())
for i in range(n):
    L.append(int(input()))

print(main(L))

