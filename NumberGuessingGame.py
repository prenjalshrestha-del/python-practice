print("Welcome to the number guessing game!")
import random
number = random.randint(1, 100)
user_guess = int(input("Guess a number between 1 and 100: "))
attempt = 0
while user_guess != number:
    attempt += 1
    if user_guess < number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    user_guess = int(input("Guess a number between 1 and 100: "))
    attempt += 1
if attempt < 5:
    print("Great job! You guessed the number in", attempt, "attempts.")
else:
    print("You guessed the number in", attempt, "attempts. Better luck next time!")
    
print("Congratulations! You guessed the correct number:", number)
print("Thank you for playing the number guessing game!")
print("Number of attempts:", attempt)

