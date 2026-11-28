def thing(n):
    if n == 0 or n == 1:
        return 1
    return n * thing(n-1)

number = int(input("enter a number : "))
result = thing(number)
print("thing:",result)