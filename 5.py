n = int(input())

def main(n):
    L = []
    for i in range(len(str(n))):
        L.append((n // (10**i)) % 10)
    return L[::-1]

print(main(n))

