# Define the valid gender options
valid_genders = {"m", "m", "f", "F"}

while True:
    gender = input("Please enter your gender (m, M, f, F): ").strip().lower()

    if gender in valid_genders:
        # Exit the loop if input is valid
        break
    else:
        print("Invalid input. Please try again.\n")

# Confirmation message
print(f"Your gender is: {gender.capitalize()}")


