import random


# logic for game
def gameWin(comp, player):
    if comp == player:
        None
    elif comp == 'r':
        if player == 'p':
            return True
        elif player == 's':
            return False
    elif comp == 'p':
        if player == 'r':
            return False
        elif player == 's':
            return True
    elif comp == 's':
        if player == 'p':
            return False
        elif player == 'r':
            return True


while True:
    # Taking input from computer using random function
    print("\nComputer Turn......Done\n")
    choice = random.randint(1, 3)
    if choice == 1:
        comp = 'r'
    elif choice == 2:
        comp = 'p'
    else:
        comp = 's'

    # Taking input from user
    player = input("Player turn \nRock for r\nPaper for p\nscissor for s\nEnter Your Choice : ")
    if player == 'r' or player == 'p' or player == 's':
        # Printing choices
        print(f"\nComputer Choose : {comp}")
        print(f"Player Choose : {player}")

        # calculating result
        a = gameWin(comp, player)

        # Result of game
        if a == None:
            print("\nMatch is Tie !\n ")
        elif a == True:
            print("\nPlayer Has Won !\n ")
        else:
            print("\nPlayer Has Lost !\n")

    # user choose wrong option
    else:
        print('''\n"Enter valid Choice"\n''')

    # EXit logic
    e = input("For Exit The Game Press 'yes' OR To continue the game Press Enter : ")
    if e == 'yes':
        break
