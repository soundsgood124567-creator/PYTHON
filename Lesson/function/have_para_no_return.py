def bank(bal,name, withdraw):

    print(f"name : {name}")
    print(f"balance : {bal}")
    print(f"with draw amount : {withdraw}")
    if withdraw<bal:
        bal=bal-withdraw
        print("status : successfully")
        print(f"remaining balance : {bal}")



name = input("Enter name : ")
bal=int(input("Enter balance : "))
withdraw=int(input("Enter withdraw amount : "))

bank(bal,name, withdraw)  