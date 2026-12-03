# Intentional infinite loop
while True:
    # Ask user for a score
    user_input = input("Enter your game score (or type 'stop' to quit): ")

    #Check if the user wants to stop
    if user_input.strip().lower() == "stop":
        print("Game session ended!")
        break

    #cast input to int and check score
    try:
        score = int(user_input)
        if score > 100:
            print("Wow! That’s a new high score!")
        else:
            print("Good try, keep playing!")
    except ValueError:
        print("Invalid input. Please enter a number or 'stop'.")
