import random

def play_game():
    print("Welcome to the Random Number Guessing Game!")
    lower = 1
    upper = 100
    number = random.randint(lower, upper)
    attempts = 0
    print(f"I'm thinking of a number between {lower} and {upper}.")
    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid integer.")

def main():
    while True:
        play_game()
        again = input("Do you want to play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
