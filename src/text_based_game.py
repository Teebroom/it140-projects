
# Project Two: Haunted Mansion Text-Based Adventure Game
# Student Name: Tiara Broomfield

def show_instructions():
    """Display the game objective and available commands."""
    print("\nWelcome to the Haunted Mansion!")
    print("Explore the mansion and collect all six important objects.")
    print("Avoid the Mad Scientist until you have collected everything.")
    print("Collect all six items and enter the Laboratory to win!")
    print("\nAvailable Commands:")
    print("Move: go north, go south, go east, go west")
    print("Collect an item: get 'item name'")
    print("Type 'quit' to exit the game.")
    print("----------------------------------------")


def show_status(current_room, inventory, rooms):
    """Display the player's current room, inventory, and available item."""
    print("\n----------------------------------------")
    print("You are in the", current_room)
    print("Inventory:", inventory)

    # Display the item in the current room, if one exists.
    if "item" in rooms[current_room]:
        print("You see a", rooms[current_room]["item"])
    else:
        print("There are no items in this room.")

    print("----------------------------------------")


def main():
    """Run the main Haunted Mansion gameplay loop."""

    # Dictionary connecting rooms and their directions.
    # Each room contains an item except the Entrance Hall
    # and the Laboratory, which contains the villain.

    rooms = {
        "Entrance Hall": {
            "north": "Study",
            "east": "Library",
            "south": "Dining Room",
            "west": "Kitchen"
        },

        "Study": {
            "south": "Entrance Hall",
            "east": "Conservatory",
            "item": "Secret Map"
        },

        "Library": {
            "west": "Entrance Hall",
            "south": "Basement",
            "item": "Ancient Book"
        },

        "Conservatory": {
            "west": "Study",
            "south": "Kitchen",
            "item": "Crystal"
        },

        "Dining Room": {
            "north": "Entrance Hall",
            "east": "Basement",
            "item": "Silver Key"
        },

        "Kitchen": {
            "east": "Entrance Hall",
            "north": "Conservatory",
            "item": "Lantern"
        },

        "Basement": {
            "north": "Library",
            "west": "Dining Room",
            "east": "Laboratory",
            "item": "Mechanical Gear"
        },

        "Laboratory": {
            "west": "Basement"
        }
    }

    # Set the player's starting room.
    current_room = "Entrance Hall"

    # Create an empty inventory for collected items.
    inventory = []

    # Set the total number of items needed to win.
    total_items = 6

    # Display the game instructions.
    show_instructions()

    # Main gameplay loop.
    while True:

        # Display the player's current status.
        show_status(current_room, inventory, rooms)

        # Ask the player for their next command.
        command = input("Enter your move: ").strip()

        # Convert the command to lowercase for validation.
        command = command.lower()

        # Allow the player to exit the game.
        if command == "quit":
            print("Thanks for playing the Haunted Mansion!")
            break

        # Handle movement commands.
        elif command.startswith("go "):

            direction = command[3:]

            # Check whether the direction is valid.
            if direction in rooms[current_room]:

                # Move the player to the selected room.
                current_room = rooms[current_room][direction]

                print("You moved to the", current_room)

                # Check whether the player entered the villain's room.
                if current_room == "Laboratory":

                    if len(inventory) == total_items:
                        print("\nCongratulations!")
                        print("You collected all six items and defeated")
                        print("the Mad Scientist!")
                        print("Thanks for playing the game. Hope you enjoyed it.")
                        break

                    else:
                        print("\nThe Mad Scientist has caught you!")
                        print("You entered the Laboratory before collecting")
                        print("all six items.")
                        print("GAME OVER!")
                        print("Thanks for playing the game. Hope you enjoyed it.")
                        break

            else:
                print("You cannot go that way.")
                print("Please enter a valid direction.")

        # Handle item collection commands.
        elif command.startswith("get "):

            # Get the requested item name.
            requested_item = command[4:].strip()

            # Check whether the current room contains an item.
            if "item" in rooms[current_room]:

                room_item = rooms[current_room]["item"]

                # Check whether the requested item matches.
                if requested_item == room_item.lower():

                    # Add the item to the player's inventory.
                    inventory.append(room_item)

                    # Remove the item from the room.
                    del rooms[current_room]["item"]

                    print("You collected the", room_item + "!")
                    print("Your inventory now contains:", inventory)

                else:
                    print("That item is not available in this room.")
                    print("Please enter the correct item name.")

            else:
                print("There is no item to collect in this room.")

        # Handle invalid commands.
        else:
            print("Invalid command.")
            print("Please enter 'go' followed by a direction,")
            print("or 'get' followed by an item name.")


# Start the game.
if __name__ == "__main__":
    main()
