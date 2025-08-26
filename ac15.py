# Ask the user to enter their age
age_input = input("Enter your age: ")

# Check if the input is a valid integer
if age_input.isdigit():
    age = int(age_input)
    
    # Check if age is odd or even
    if age % 2 == 0:
        print(f"Your age ({age}) is even.")
    else:
        print(f"Your age ({age}) is odd.")
else:
    print("Invalid input. Please enter a whole number without letters or decimals.")
