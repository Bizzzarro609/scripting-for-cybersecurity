list1 = [1, 2, 3, 4, 5]
list2 = [5, 4, 3, 2, 1]

for i in list1[:]:
    if i in list2:
        list1.remove(i)
        list2.remove(i)

if len(list1) == 0 and len(list2) == 0:
    print(True)
else:
    print(False)

