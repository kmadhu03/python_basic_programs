#bank loan creteria 
age = int(input("enter your age: "))
if age <=18:
    print("not eligible for loan")
elif age >=19 and age <=30:
    salary = int(input("enter your salary: "))
    if salary >30000:
        print("your eligible for loan of 40 percent based on your salary")
    else:
        print("your not eligible for loan based on your salary")
elif age >=31 and age<=40:
    salary = int(input("enter your salary: "))
    if salary >30000 and salary<=50000:
        print("your eligible for loan of 50 percent based on your salary")
    elif salary >=51000:
        print("your eligible for loan of 60 percent based on your salary")
    

