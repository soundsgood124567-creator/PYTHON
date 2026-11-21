import os
name = ""
score = ""
while True :
    print("1.Add student")
    print("2.show student")
    print("3.search student")
    print("4.update student")
    print("5.delete student")
    print("6.average student")
    print("7.exit")
    choice = int(input("Enter a choice (1,2,3,4,5,6,7) : "))
    match choice:
        case 1:
            os.system("cls")
            name=input("Enter student name : ")
            score=int(input("Enter student score(0-100) : "))
        case 2:
            os.system("cls")
            print(f"student name : {name}")
            print(f"student score : {score}")
        case 3:
            os.system("cls")
            search_name = input("enter student name to search : ")
            if search_name == name:
                print(f"student name : {name}")
                print(f"student score : {score}")
            else :
                print("name not found")
        case 4:
            os.system("cls")
            up_name = input("Enter student name to update : ")
            if up_name == name:
                name=input("Enter student name : ")
                score=int(input("Enter student score(0-100) : "))
            else:
                print("Name not found")
        case 5:
            os.system("cls")
            del_name = input("Enter student name to delete : ")
            if del_name == name:
                name = " "
                score = " "
                print("studernt deleted")
        case 6:
            os.system("cls")
            average=score
            print(f"average score = {average}")
        case 7:
            break