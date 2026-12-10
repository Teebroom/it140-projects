
"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"}
}

# Set the player's starting room.
current_room = "Great Hall"

# Gameplay loop continues until the player exits.
while current_room != "exit":

    # Display the player's current room.
    print("\nYou are currently in the", current_room)

    # Ask the player for a movement command or exit.
    command = input(
        "Enter a command (go north, go south, go east, "
        "go west, or exit): "
    ).strip().lower()

    # Check if the player wants to exit.
    if command == "exit":
        current_room = "exit"
        print("Thank you for playing!")

    # Check if the player entered a movement command.
    elif command.startswith("go "):

        # Extract the direction from the command.
        direction = command[3:].strip()

        # Check whether the direction is valid for the current room.
        if direction in rooms[current_room]:

            # Move the player to the connected room.
            current_room = rooms[current_room][direction]

            print("You moved to the", current_room)

        else:
            # Display an error for an invalid direction.
            print("You cannot go that way!")

    else:
        # Handle commands that are not recognized.
        print("Invalid command. Please enter a valid move or exit.")

print("Game over.")
