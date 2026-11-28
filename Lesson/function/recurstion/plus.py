def add(n):
    if n == 0 or n == 1:
        return 1
    return n + add(n-1)

number = int(input("enter a number : "))
result = add(number)
print("total:",result)