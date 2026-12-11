a = int(input(">>>"))
b = 1
space = (a * 2) - 1
space1 = 0

for x in range(0, (a * 2)) :
    if space >= 0 :
        print(" " * space + "*" * b)
        b += 2
        space -= 1
    if space == 0 :
        print(" " * space1 + "*" * b)
        space1 += 1
        b -= 2