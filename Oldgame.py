import random
score = 0 

print ("Welcome!!!")

win = False
while win == False:

    print(" ----------------------- ")
    print(" 1 repesent Rock")
    print(" 2 repesent paper")
    print(" 3 repesent Scissors")
    print(" ----------------------- ")

    UserInput = int(input("lets play!, choose number your number: "))

    RobotInput = random.randrange(1,3)

    if (UserInput == 1) and (RobotInput == 1):
        win = False
        print(" Tie ")

    if (UserInput == 3) and (RobotInput == 1):
        win = False
        print(" Lose ")
        score = score -1
        print(score)

    if (UserInput == 2) and (RobotInput == 1):
        win = False
        print(" Win yooooo ")
        score = score +1
        print("your score is" , score)
        

    if (UserInput == 1) and (RobotInput == 3):
        win = False
        print(" Win ")
        score = score+1
        print ("your score is", score)

    if (UserInput == 2) and (RobotInput == 2):
        win = False
        print(" Tie ")
        print(" You have acieved no score ")

    if (UserInput == 3) and (RobotInput == 3):
        win = False
        print(" Tie ")
        print(" You have acieved no score ")

    if (UserInput == 1) and (RobotInput == 2):
        win = False
        print(" Lose ")
        score = score -1
        print(score)


    if (UserInput == 2) and (RobotInput == 3):
        win = False
        print(" Lose ")
        score = score -1
        print(score)

    if (UserInput == 3) and (RobotInput == 2):
        win = False
        print(" Win yooooo ")
        score = score +1
        print("your score is" , score)

quit
print ("your final score is", score)
