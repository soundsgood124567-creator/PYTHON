# a=int(input("Enter a number : "))
# b=int(input("Enter a number : "))


# compare=lambda a,b: a if a>b else b
# result=compare(a,b)
# print(f"biggest number : {result}")



# price=int(input("Enter the price of the product : "))
# qty=int(input("Enter the quantity of the product : "))

# total=lambda price,qty : price*qty
# result=total(price,qty)
# print(f"total bill : {result}")


number=int(input("enter a number : "))
check=lambda number: "even" if number% 2 == 0 else "oddd"
result=check(number)
print(f"This number is : {result}")