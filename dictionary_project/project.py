import json
from difflib import get_close_matches

# opening file in which data has been stored
data = json.load(open("data.json"))


# logic function
def s(word):
    # making all contains of file in lower case
    word = word.lower()

    # if our word find directly in file
    if word in data:
        return data[word]

    # if our word is small
    elif word.title() in data:
        return data[word.title]

    # if our WORD is upper case
    elif word.upper() in data:
        return data[word.upper()]

    # if our word spelling is minor incorrect so we showing suggestion
    elif len(get_close_matches(word, data.keys())) > 0:
        print("\nYou mean to say %s ? " % get_close_matches(word, data.keys())[0])
        decide = input("\nPress y for yes n for no : ")
        if decide == "y":
            return data[get_close_matches(word, data.keys())[0]]
        elif decide == "n":
            return "\nPlease check your spelling and try again : "
        else:
            return "\nYou entered wrong spelling "

    # if spelling is incorrect
    else:
        print("\nPlease check your spelling and try again : ")


while True:
    # Taking input from user
    word1 = input("\nEnter the word you went to search : ")

    # calling logic function to search in dictionary
    result = s(word1)

    if type(result) == list:
        # if multiple meaning occurred and user have each meanings in new line form dictionary
        print("\n")
        for item in result:
            print(item)
    else:
        # if there is only one meaning in dictionary
        print(result)
