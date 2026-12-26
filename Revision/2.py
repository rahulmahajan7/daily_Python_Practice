no = int(input("Enter number: "))
sdigit = int(input("Enter search digit: "))
flag = False
while no != 0:
 rem = no % 10
 no = no // 10
 if rem == sdigit:
    flag = True
    break
print("Digit found" if flag else "Digit not found")