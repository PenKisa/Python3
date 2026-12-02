a = [1, 1, 2, 3, 4, 4, 5, 6, 6]
b = []

for x in range(0, len(a)) :
    if a[x] not in b :
        b.append(a[x])

print(b)