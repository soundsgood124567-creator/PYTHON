# a = int(input("Enter a number : "))
# b = int(input("Enter a number : "))

# add = lambda a,b:a+b

# result= add(a,b)
# print(f"sum : {result}")




# a = int(input("Enter a number : "))
# b = int(input("Enter a number : "))

# bigger = lambda a,b: a if a>b else b
# result =bigger(a,b)

# print (f"biggest number : {result}")


a = int(input("Enter a number : "))
b = int(input("Enter a number : "))

print("1. addition")
print("2. substraction")
print("3. multiplcation")
print("4. divison")
choice = int(input("enter a choice(1,2,3,4) : "))
match choice:
    case 1:
        add =lambda a,b :a+b
        result= add(a,b)
        print(f"addition : {result}")
    case  2:
        subtac=lambda a,b:a-b
        result=subtac(a,b)
        print(f"substraction = {result}")
    case 3 :
        muti=lambda a,b:a*b
        result=muti(a,b)
        print(f"multiplcation = {result}")
    case 4:
        divide=lambda a,b:a/b
        result=divide(a,b)
        print(f"divison = {result}")