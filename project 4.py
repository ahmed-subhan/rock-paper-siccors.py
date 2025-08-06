import random

choices = ['Rock', 'Paper', 'Scissor']

def game():
    user_choice = input("Okay! Choose 'Rock', 'Paper', or 'Scissor': ").capitalize()
    computer_choice = random.choice(choices)

    if user_choice not in choices:
        print("Invalid input!")
        return

    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == 'Rock' and computer_choice == 'Scissor') or \
         (user_choice == 'Paper' and computer_choice == 'Rock') or \
         (user_choice == 'Scissor' and computer_choice == 'Paper'):
        print("Yay! You won! 🎉")
    else:
        print("You lost! 😔")

print("😊 Welcome to Rock, Paper, Scissors! 🎉")

user_name = input("What is your name? ").strip()
if not user_name:
    user_name = "User"

user_reply = input(f"Dear {user_name}, do you want to play Rock, Paper, Scissors? (yes/no): ").lower()
if user_reply == "yes":
    while True:
        game()
        again = input("Do you want to play again? (yes/no): ").lower()
        if again == "no":
            print("Okay BYEEEE!")
            break
        elif again != "yes":
            print("Invalid answer!")
elif user_reply == "no":
    print("Okay BYEEEE!")
else:
    print("Invalid answer!")
