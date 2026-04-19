import random

def get_valid_guess():
    """Ensures the user enters an actual number to prevent crashes."""
    while True:
        try:
            guess = int(input("Enter your guess: "))
            return guess
        except ValueError:
            print("❌ Invalid input! Please enter a whole number.")

def play_game():
    print("="*30)
    print("🎯 GUESS THE NUMBER")
    print("="*30)
    
    # 1. Setting Difficulty
    print("\nChoose Difficulty:")
    print("1. Easy (15 attempts, 1-50)")
    print("2. Medium (10 attempts, 1-100)")
    print("3. Hard (5 attempts, 1-200)")
    
    choice = input("Select (1/2/3): ")
    
    if choice == '1':
        limit, max_attempts = 50, 15
    elif choice == '3':
        limit, max_attempts = 200, 5
    else:
        limit, max_attempts = 100, 10  # Default to Medium

    secret_number = random.randint(1, limit)
    attempts = 0

    print(f"\nI've picked a number between 1 and {limit}.")
    print(f"You have {max_attempts} attempts. Good luck!")

    # 2. Main Game Loop
    while attempts < max_attempts:
        print(f"\n--- Attempt {attempts + 1} of {max_attempts} ---")
        guess = get_valid_guess()
        attempts += 1

        if guess < secret_number:
            print("📈 Too low!")
        elif guess > secret_number:
            print("📉 Too high!")
        else:
            print(f"🎉 BOOM! You guessed it in {attempts} tries!")
            return # Exit the function because they won

    print(f"\n💀 Game Over! The number was {secret_number}. Better luck next time!")

if __name__ == "__main__":
    while True:
        play_game()
        again = input("\nPlay again? (y/n): ").lower()
        if again != 'y':
            print("Thanks for playing! Catch you later.")
            break