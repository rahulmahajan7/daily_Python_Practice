# How can you calculate the power of a number using a while loop? Explain the concept of base
# and index.
base= int(input("Enter number"))
index=int(input("Enter number"))
p=1
if index<0:
    print("Index should be positive")
elif index==0:
    print("Power of number is 1")
else:
    while index>0:
        p=p*base
        index=index-1
    print("Power of number is ",p)