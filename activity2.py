import random

while True:
    user_action = input("Enter a choise (Rock, Paper, Sissors): ")

    possible_actions = ["Rock", "Paper", "Sissors"]

    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {user_action}, computer chose {computer_action}.\n")

    if user_action == computer_action:
        print(f"Both players selected {user_action}. It's a tie!")
    elif user_action == "Rock":
        if computer_action == "Sissors":
            print("Rock smashes Sissosr! You win!")
        else:
            print("Sissors cuts Paper! You lost")
    elif user_action == "Sissors":
        if computer_action == "Paper":
            print("Sissors cuts Paper! You win!")
        else:
            print("Rock smashes Sissosr! You lost")
    else:
        print("Rock smashes Sissosr! You lost")

    play_again = input("Play again? (y/n): ")
    if play_again != "y":
        break