import random
playing = True
number = str(random.randint(10, 20))

print("i will generate number from 0 to 9, and have to guess the number one digit at a time")
print("the game ends when you get 1 hero")
while playing:
    guess = input("give me your best guide! \n")
    if number == guess:
        print("you win the game")
        print("the number was", number)
        break
    else:
        print("your guess isn't quite right, try again. \n")
