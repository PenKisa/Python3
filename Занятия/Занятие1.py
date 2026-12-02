word = input("напишите слово >>>")
a = []
b = []
for x in range(0, len(word)) :
    if x <= 2 :
        a.append(word[x])
    if x >= 2 :
        b.append(word[x])

if a[0] == b[len(b) - 1] and a[1] == b[len(b) - 2] and a[2] == b[len(b) - 3] :
    print(f"слово {word} - палиндром")
else :
    print("ERROR")

#T_T T^T T-T

elka = int(input("введите число"))
x = 1
space = elka - 1
for i in range(0, elka) :
    print(" " * space + "*" * x)
    x += 2
    space -= 1



# word = input()
# is_correct = True

# for index in range(0, len(word)//2):
#     if word[index] != word[len(word)-1-index]:
#         print("НЕ подходит")
#         is_correct = False
#         break

# if is_correct:
#     print("Подходит")