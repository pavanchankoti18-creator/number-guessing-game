# Number Guessing Game

attempt_chance = 5
random_number = 100

while attempt_chance > 0:

    guess_number = int(input("Enter a number between 1 and 1000: "))

    # Check range
    if guess_number < 1 or guess_number > 1000:
        print("Please enter a number between 1 and 1000")
        continue

    # Check the guess
    if guess_number < random_number:
        print("Ohh, go higher")

    elif guess_number > random_number:
        print("Ohh, go lower")

    else:
        print(" Congrats! You are right!")
        break

    # Reduce attempts
    attempt_chance -= 1
    print("Attempts left:", attempt_chance)

# If all attempts are finished
if attempt_chance == 0:
    print("Your limit is exceeded!")
    print("The correct number was:", random_number)

print("Thank you!!!")