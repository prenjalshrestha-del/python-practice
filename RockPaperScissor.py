import random
guess_option = ["rock", "paper", "scissors"]
print("Welcome to the Rock, Paper and Scissors game!")
user_score = 0
computer_score = 0
play_again = "yes"
while play_again == "yes":
    user = input("Choose rock, paper or scissors: ").lower()
    if user not in guess_option: 
        print("Invalid input! Please choose rock, paper or scissors.")
        continue
    computer = random.choice(guess_option)
    print("You choose:", user)
    print("Computer choose:", computer)

    if user == computer:
        print("It's a tie!")
    elif user == "rock" and computer == "scissors" or\
        user == "paper" and computer == "rock" or\
        user == "scissors" and computer == "paper":
        print("Congratulation Pranjal you win!")
        user_score += 1
        print("Your current score:", user_score)
    else:
        print("Sorry! You lose. Better luck next time!")
        computer_score += 1
        print("Computer score:", computer_score)

    play_again = input("Do you want to play again? (yes/no): ").lower()

print("------FINAL SCORE------")
print("Your score:", user_score)
print("Computer score:", computer_score)
if user_score > computer_score:
    print("Congratulations! You won the game!")
elif user_score < computer_score:
    print("Sorry! You lost the game. Better luck next time!")
else:
    print("It's a tie! Well played!")    
print("Thank you for playing the Rock, Paper and Scissors game!")
