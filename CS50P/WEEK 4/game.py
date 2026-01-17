import random
# prompt for level until positive no found
while True:
    try:
        n = int(input("Level: "))
        if n > 0:
                 break
    except ValueError:
        pass        # try again

target = random.randint(1, n+1)
# prompt for guess until correct ans
while True:
    try:
            guess = int(input("Guess: "))
            if guess <= 0:
                continue
            if guess < target:
                print("Too small!")
            elif guess > target:
                print("Too large!")
            else:
                print("Just right!")
                break
    except ValueError:
        pass        # try again
