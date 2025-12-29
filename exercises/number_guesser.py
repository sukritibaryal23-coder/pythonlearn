import random
count=0
number_guess=random.randint(1,100)
while True:
    count+=1
    guess=input("enter a number between 1 to 100(q to quit): ")
    if guess.lower()=="q":
        break
    elif not guess.isdigit():
        print("invalid input")
    elif int(guess)<number_guess:
        print("too low")
    elif int(guess)>number_guess:  
        print("too high")
    elif int(guess)==number_guess:
        print(f"you guessed it right. The number is {number_guess}")
        print(f"you guessed in {count} attempts")
        break
