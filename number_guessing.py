import random as ra

while True :
    att = 0

    choice = int(input("""Press 1 for Easy (1 to 10)
Press 2 for Medium (1 to 50)
Press 3 for Hard (1 to 100)
Enter choice: """))

    if choice == 1:
        end = 10
        max_attempts = 3
    elif choice == 2:
        end = 50
        max_attempts = 7
    elif choice == 3:
        end = 100
        max_attempts = 10
    else:
        print("Enter valid input")
        exit()

    number = ra.randint(1, end)


    while att < max_attempts:
        try:
            guess = int(input(f"Guess number between 1 to {end}: "))
            att += 1

            if guess > number:
                print("Too High")
            elif guess < number:
                print("Too Low")
            else:
                print(" Correct guess!!")
                print(f"You guessed it in {att} attempts")
                break

        except ValueError:
            print("Enter valid input")

    if att == max_attempts and guess != number:
        print(" Game Over!")
        print(f"The correct number was {number}")

    x= input("Write 'Y' to replay the Game!")
    if x!="Y":
        break
  
