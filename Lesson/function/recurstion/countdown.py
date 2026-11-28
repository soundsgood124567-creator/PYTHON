def countdown(n):
    if n ==0:
        return 
    print(n)
    countdown(n - 1)
number = int(input("enter a number : "))
countdown(number)