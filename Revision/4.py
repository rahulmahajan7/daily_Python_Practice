lst = [10, 20, 30, 40, 50]
index, value = 2, 100
lst.append(0)
i = len(lst) - 2
print("Before",lst)
while i >= index:
 lst[i + 1] = lst[i]
 i = i - 1
lst[index] = value
print("After",lst)