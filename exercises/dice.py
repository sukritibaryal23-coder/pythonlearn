import random

dice_faces = {
    1: (
        "+-------+\n"
        "|       |\n"
        "|   o   |\n"
        "|       |\n"
        "+-------+"
    ),
    2: (
        "+-------+\n"
        "| o     |\n"
        "|       |\n"
        "|     o |\n"
        "+-------+"
    ),
    3: (
        "+-------+\n"
        "| o     |\n"
        "|   o   |\n"
        "|     o |\n"
        "+-------+"
    ),
    # Continue similarly for 4, 5, 6
    4: (
        "+-------+\n"
        "| o   o |\n"
        "|       |\n"
        "| o   o |\n"
        "+-------+"
    ),      
    5: (
        "+-------+\n"
        "| o   o |\n"
        "|   o   |\n"
        "| o   o |\n"
        "+-------+"
    ),
    6: (
        "+-------+\n"
        "| o   o |\n"
        "| o   o |\n"
        "| o   o |\n"
        "+-------+"
    )

}

while True:
    dice=input("do you want to roll a dice? (y/n): ")
    if dice.lower()=="y":
        dice1=random.randint(1,6)
        dice2=random.randint(1,6)
        print(f"you rolled {dice1+dice2}")
        print(dice_faces[dice1])
        print(dice_faces[dice2])
    elif dice.lower()!="y" and dice.lower()!="n":
        print("invalid input")
    elif dice.lower()=="n":
        print("out of the game")
        break


