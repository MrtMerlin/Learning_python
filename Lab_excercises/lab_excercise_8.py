def alphanumeric(user_input):
    if user_input.isalnum():
        return True
    else:
        return False

user_input = input("Please enter a key using both numbers and letters: ")

print (alphanumeric(user_input))
