import random
playing=True
number=str(random.randint(0,9))
print("i will generate a number between 0 and 9. guess and enter any number one digit at a time.")
print("the game ends when you have one hero.")
while playing:
 guess=input("enter your guess: ")
 if guess==number:
    print("you have won the game!!!!")
    print("the number was",number)
    break
 else:
    print("you can try again next time.")