import random 

def play_game():
    lucky_number = random.randint(1, 100)


    while True: 
        user_guess = int(input("Enter your guess: "))
        
        if user_guess == lucky_number:
            print("Congratulations! You guessed the lucky number!")
            break
        elif user_guess < lucky_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
        
    print("thanks for playing!")


play_game()