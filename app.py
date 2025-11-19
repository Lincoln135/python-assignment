# Welcome message (Task 1)
print("Welcome to the Gym Progress Calculator!")

# Ask the user for input (Task 2)
minutes = input("How many minutes did you work out today? ")

# Try converting the input and performing a calculation 
try:
    # Convert the input into a number
    minutes = float(minutes)

    # Calculate total weekly workout time
    weekly_minutes = minutes * 7

except ValueError:
    # Prompt the user if the input is invalid
    print("Please enter a valid number for workout minutes.")
    exit()

# Display the result clearly
print(f"If you keep this pace, you'll work out for about {weekly_minutes} minutes this week!")


# This program asks the user how many minutes they worked out today,
# checks that the input is valid, calculates weekly workout time,
# and prints the result for the user.
