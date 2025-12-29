import random

rand_num = random.randint(1, 100)
previous_guess = None
count = 0

print("Guess the number between 1 and 100 (q to quit):")

while True:
    user_input = input("Enter your guess: ")

    if user_input.lower() == 'q':
        print("You chose to quit the game.")
        break

    try:
        guess = int(user_input)
        count += 1
        #Ansi escape codes for colored output:
        # print("\033[92mCongratulations! You guessed the number!\033[0m")
        if guess == rand_num:
            print(f"\033[92mCorrect! You guessed it in {count} attempts.\033[0m")
            break
        if guess < 1 or guess > 100:
            print("\033[91mError! Please guess a number within the range of 1 to 100.\033[0m") #prints in red
            continue

        if previous_guess is None:
            if guess < rand_num:
                print("\033[33mToo low. Go higher.\033[0m")
            else:
                print("\033[33mToo high. Go lower.\033[0m")

        else:
            previous_distance = abs(rand_num - previous_guess)
            current_distance = abs(rand_num - guess)

            if current_distance < previous_distance:
                print("\033[33mYou are closer than your last guess.\033[0m")
            else:
                print("\033[33mYou are farther than your last guess.\033[0m")
                if guess < rand_num:
                    print("\033[33mYou are drifting farther toward 1.\033[0m")
                else:
                    print("\033[33mYou are drifting farther toward 100.\033[0m")

            if guess < rand_num:
                print(f"\033[33mGo higher than {guess}.\033[0m")
            else:
                print(f"\033[33mGo lower than {guess}.\033[0m")

        previous_guess = guess

    except ValueError:
        print("\033[91mInvalid input. Please enter an integer between 1 and 100.\033[0m")
