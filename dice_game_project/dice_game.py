import random


# dice interface
def choice(number):
    if number == 1:
        print("----------")
        print("[        ]")
        print("[   0    ]")
        print("[        ]")
        print("----------")
    elif number == 2:
        print("----------")
        print("[        ]")
        print("[ 0    0 ]")
        print("[        ]")
        print("----------")
    elif number == 3:
        print("----------")
        print("[   0    ]")
        print("[   0    ]")
        print("[   0    ]")
        print("----------")
    elif number == 4:
        print("----------")
        print("[ 0    0 ]")
        print("[        ]")
        print("[ 0    0 ]")
        print("----------")
    elif number == 5:

        print("----------")
        print("[ 0    0 ]")
        print("[   0    ]")
        print("[ 0    0 ]")
        print("----------")
    else:
        print("----------")
        print("[ 0    0 ]")
        print("[ 0    0 ]")
        print("[ 0    0 ]")
        print("----------")


# for infinity loop
while True:

    # selecting random number
    number = random.randint(1, 6)

    # calling logic function
    choice(number)

    # for roll again and exit logic
    a = input("\nRoll again press Enter For Exit press yes : ")
    if a == "yes":
        break
    print("\n")
