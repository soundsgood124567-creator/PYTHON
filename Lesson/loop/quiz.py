
score = 0

while True:
    print("----------quiz----------")
    print("1.start quiz")
    print("2.show quiz")
    print("3. reset score")
    print("4.help")
    print("5.exit")

    option = int(input("Enter your chioce(1,2,3,4,5) : "))

    match option:
        case 1:
            print("what shape is a football?")
            print("A. sqaure")
            print("B. rectangle")
            print("C. sphere ")
            print("D. idk")

            q1=input("Enter your choice : ")
            if q1 == "c":
                print("correct!")
                score = score + 1
            else:
                print("incorrect")

            print("what is 2+2?")
            print("A. 1")
            print("B. 2")
            print("C. 3 ")
            print("D. 4")

            q2=input("Enter your choice : ")
            if q2 == "d":
                print("correct!")
                score = score + 1
            else:
                print("incorrect")

            print("waht is 1+1")
            print("A. 1")
            print("B. 2")
            print("C. 3 ")
            print("D. 4")

            q3=input("Enter your choice : ")
            if q3 == "b":
                print("correct!")
                score = score + 1
            else:
                print("incorrect")

            print("Quiz Finished!")

        case 2:
            print("Your Score =", score)

        case 3:
            score = 0
            print("Score has been reset!")

        case 4:
            print("----------Help----------")
            print("if you need help contact 1000133131")


        case 5:
            print("Thank you for playing!")
            break

