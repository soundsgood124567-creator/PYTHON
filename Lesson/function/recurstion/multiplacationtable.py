def table(number,i):
    if i>5:
        return
    print(number , "x" , i, "=", number*i)
    table(number ,i + 1)
number = int(input("enter a numbrt : "))
table(number  , 1)