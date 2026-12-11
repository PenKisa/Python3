a = int(input(">>>"))
b = 1
space = a // 2
space1 = 0
print(" " * space + "*" * b)
for x in range(0, a) :
    if space > 0 :
        b += 2
        space -= 1
        print(" " * space + "*" * b)
    elif space <= 0 :
        b -= 2
        space1 += 1
        print(" " * space1 + "*" * b)