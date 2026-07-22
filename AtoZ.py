r = 1
c = 0

for i in range(65, 91):
    print(chr(i), end=" ")
    c += 1

    if r == c:
        print()
        r += 1
        c = 0

print()
