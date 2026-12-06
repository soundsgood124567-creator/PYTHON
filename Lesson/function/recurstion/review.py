# def countdown (number):
#     if number == 0:
#         return

#     print (number)
#     countdown (number -1)

# number =float(input("enter a number"))


# countdown(number)
def table (number,i):
    if i>10:
        return 
    print (number , "x" , i, "=" , number * i)
    table(number, i+1)


number=int(input("Enter a numbert : "))
table(number ,1)

