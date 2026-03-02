#% -> extracting the last number
#//-> removing the last number
number = int(input("enter the three digit number: "))
sum = 0
while number >0:
    digit = number%10
    sum = sum+(digit**3)
    number= number//10
print(sum)