def number_guessing_game():
    import random
    print("NUMBER GUESSING GAME!!!")
    print("Guess the number between 1 to 100")
    secrect_number = random.randint(1,100)
    for i in range(0,10):
        try:
            user_input = int(input("Enter the number:"))
            if user_input <1 or user_input >100 :
                print("Invalid number please enter the number between 1-100")
            elif user_input > secrect_number :
                print("Your Number is Higher!")
            elif user_input < secrect_number :
                print("Your Number is Lower!")
            else:
                print("Correct number!!!")
                break 
        except ValueError:
            print("invalid characters , not recoganized. please enter thr number brtween 1-100 to play this game")
            
    if secrect_number == user_input:
        print(f"Congratulations,you have guess this number {secrect_number} in {i} attempts")
    else:
        print("sorry! all your trails is exceeded. Try again!!")
number_guessing_game()