list1 = [10, 20, 30]
list2 = [40, 50, 30]
for i in range(len(list2)):
    list1 = list1 + [list2[i]]
print(list1)