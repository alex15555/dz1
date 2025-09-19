y0, y1 = int(input()), int(input())

def main(y0, y1):
    L = []
    a = y0
    while a <= y1:
        if (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0):
           L.append(a)
        a += 1
    return L

print(main(y0, y1))
