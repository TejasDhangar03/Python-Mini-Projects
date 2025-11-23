import random


# main logic function
def hangmen(name):
    # we choosing the random word from given list
    word = random.choice(["tejas", "harshal", "khushil", "abhijay", "nayan", "saurav", "nikhil"])

    # valid letter for guessing
    validchoice = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

    # attempt to guess the word
    turns = 10

    # for storing guess made by player
    guessmade = ''

    # loop runs till random words length
    while len(word):
        main = ""

        # for latter is match with words latter
        for letter in word:

            # if latter found in guessed word
            if letter in guessmade:
                main = main + letter
            else:
                # if latter not found in guessed word then printing empty spaces
                main = main + "-" + ""

        # if word is match with main word then game is won by player
        if main == word:
            print("\nYou guessed the word successfully ... word is : ", main)
            print("\n", name, " Won the game !!!")
            break

        if turns==0:
            print("\nYou lost game word is : ", main)
            print("\n", name, " lost the game !!!")
            break

        # for guessing next letter and taking input of next latter
        print("\nGuess the word : ", main)
        guess = input("")

        # if our guess is in valid choice
        if guess in validchoice:
            guessmade = guessmade + guess
        else:
            # otherwise print the statement and take input again
            print("\nEnter valid character ")
            guess = input()

        # if guessed word is not found in word then reduced attempts
        if guess not in word:
            turns = turns - 1

            # printing interface and remaining attempts for each tries
            if turns == 9:
                print(name, "\n9 turns are left ")
                print("----------")
            elif turns == 8:
                print(name, " 8 turns are left ")
                print("     0     ")
            elif turns == 7:
                print("----------")
                print(name, " 7 turns are left ")
                print("     0     ")
                print("     |    ")
            elif turns == 6:
                print("----------")
                print(name, " 6 turns are left ")
                print("     0     ")
                print("     |     ")
                print("    /      ")
            elif turns == 5:
                print("----------")
                print(name, " 5 turns are left ")
                print("     0     ")
                print("     |     ")
                print("    / \    ")
            elif turns == 4:
                print("----------")
                print(name, " 4 turns are left ")
                print("     0     ")
                print("     |     ")
                print("    / \    ")
            elif turns == 3:
                print("----------")
                print(name, " 3 turns are left ")
                print("   \ 0 /   ")
                print("     |     ")
                print("    / \    ")
            elif turns == 2:
                print("----------")
                print(name, " 2 turns are left ")
                print("   \ 0_|/  ")
                print("     |     ")
                print("    / \    ")
            elif turns == 1:
                print("----------")
                print(name, " 1 turns are left ")
                print("   \ 0_|   ")
                print("     | \   ")
                print("    / \    ")
            elif turns == 0:
                print("----------")
                print("\nI am dead")
                print(name, " 0 turns left ")
                print("     0_|   ")
                print("    /|\   ")
                print("    / \    ")


while True:

    # for taking name of player and welcoming our player
    pname = input("\nEnter your name : ")
    print("\nWelcome ", pname)

    print("\n----------------")

    # printing instruction for player
    print("\nTry to guess the given word within 10 attempt ")

    # calling main logic function
    hangmen(pname)

    # exit game logic
    a = input("\nTo exit yhe game press y other wise press Enter to continue : ")
    if a == "y":
        break
