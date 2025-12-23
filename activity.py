import random
playing = True
number = str(random.randint(1,20))

print("I will generate a number from 0 to 9 and you have guess the number one digit at a time.")
print("The game ends when you get 1 hero!")

while playing:
    guess = input("Give your best guess! \n")
    if number == guess:
        print("you win the game!")
        print("The number was:", number)
        break