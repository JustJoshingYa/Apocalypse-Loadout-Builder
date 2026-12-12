import json
import random

# Initialize game settings
def initialize_game():
    # Weight Limit (lbs)
    weightLimit = 50

    # Supplies list
    supplies = [
        # Water & Food
        {"name": "Water Jug", "category": "Food", "weight": 8.3, "bonus": 20, "durability": None, "max_quantity": 2},
        {"name": "Can of Beans", "category": "Food", "weight": 1.0, "bonus": 5, "durability": None, "max_quantity": 8},
        {"name": "Energy Bar", "category": "Food", "weight": 0.15, "bonus": 3, "durability": None, "max_quantity": 5},

        # Medical
        {"name": "First Aid Kit", "category": "Medical", "weight": 2.5, "bonus": 18, "durability": None, "max_quantity": 2},
        {"name": "Painkillers", "category": "Medical", "weight": 0.3, "bonus": 12, "durability": None, "max_quantity": 3},
        {"name": "Water Purification Tablets", "category": "Medical", "weight": 0.1, "bonus": 10, "durability": None, "max_quantity": 3},
        {"name": "Bandages", "category": "Medical", "weight": 0.5, "bonus": 6, "durability": None, "max_quantity": 5},

        # Shelter
        {"name": "Tent", "category": "Shelter", "weight": 4.0, "bonus": 15, "durability": 15, "max_quantity": 1},
        {"name": "Sleeping Bag", "category": "Shelter", "weight": 3.0, "bonus": 12, "durability": 20, "max_quantity": 1},
        {"name": "Tarp & Sticks", "category": "Shelter", "weight": 1.5, "bonus": 8, "durability": 10, "max_quantity": 2},
        {"name": "Blanket", "category": "Shelter", "weight": 0.2, "bonus": 5, "durability": 2, "max_quantity": 2},

        # Tools
        {"name": "Duct Tape", "category": "Tools", "weight": 0.5, "bonus": 4, "durability": 5, "max_quantity": 3},
        {"name": "Binoculars", "category": "Tools", "weight": 1.5, "bonus": 6, "durability": 20, "max_quantity": 1},
        {"name": "Flashlight", "category": "Tools", "weight": 0.8, "bonus": 8, "durability": 15, "max_quantity": 2},
        {"name": "Portable Radio", "category": "Tools", "weight": 1.5, "bonus": 10, "durability": 15, "max_quantity": 1},

        # Weapons
        {"name": "Crowbar", "category": "Defense", "weight": 4.5, "bonus": 8, "durability": 25, "max_quantity": 1},
        {"name": "Bear Spray", "category": "Defense", "weight": 0.3, "bonus": 5, "durability": 3, "max_quantity": 2},
        {"name": "Compound Bow", "category": "Defense", "weight": 4.0, "bonus": 14, "durability": 15, "max_quantity": 1},
        {"name": "Machete", "category": "Defense", "weight": 3.0, "bonus": 12, "durability": 20, "max_quantity": 1},
    ]
    
    return weightLimit, supplies

# Function that keeps track of number of items in a specfic loadout
def item_count(loadout, item_name):
    # local variable to keep track of number of items in loadout already
    count = 0
    # parses through the loadout, looking for multiple items. If multiple items are found, count increases
    for item in loadout:
        if item["name"] == item_name:
            count += 1
    # returns number of item
    return count

# Display menu

def display_menu():
    print("\n===== APOCALYPSE LOADOUT SIMULATOR =====")
    print("1. View Supplies")
    print("2. View Loadout")
    print("3. Add Item")
    print("4. Remove Item")
    print("5. Clear Loadout")
    print("6. Choose Scenario")
    print("7. Check Survival Readiness")
    print("8. Save Loadout")
    print("9. Load Loadout")
    print("10. Exit")


# Display available supplies
def display_supplies(supplies):
    print("\n===== AVAILABLE SUPPLIES =====")
    # Prints a list of supplies by parsing the supplies dictionary through the 
    for i, item in enumerate(supplies, 1):
        print(f"{i}. {item['name']} - {item['weight']} lbs (Max: {item['max_quantity']})")


# Calculate total weight

def calculate_weight(loadout):
    total_weight = 0

    for item in loadout:
        total_weight += item["weight"]

    return round(total_weight, 2)


# Display current loadout

def display_loadout(loadout, weightLimit):
    print("\n===== YOUR LOADOUT =====")
    # Checks if loadout is empty
    if len(loadout) == 0:
        print("Your loadout is empty.")
    else:
        # Prints each weight of every item in the current loadout
        for i, item in enumerate(loadout, 1):
            print(i, item["name"], "-", item["weight"], "lbs")

    # Prints total weight, the weight limit, and the remaining weight after calculating total_weight
    total_weight = calculate_weight(loadout)

    print("\nTotal Weight:", total_weight, "lbs")
    print("Weight Limit:", weightLimit, "lbs")
    print("Remaining Weight:", round(weightLimit - total_weight, 2), "lbs")


# Add item to loadout
def add_item(supplies, loadout, weightLimit):
    # Displays the supplies list first to show the user the supplies they can add to their loadout
    display_supplies(supplies)

    # A try except block is necessary to catch if the user enters something other than a valid number like a string
    try:
        # User Input
        choice = int(input("\nChoose an item to add: "))

        # If the user inputted a number, check if its out of range for the number of supplies avalible
        if choice < 1 or choice > len(supplies):
            print("Invalid item selection.")
            return
        
        # Takes the number that the user inputted and translates it to supplies list
        item = supplies[choice - 1]
        # Finds the current quantity of item selected in the selected loadout
        current_quantity = item_count(loadout, item["name"])

        # Quantity Check
        if current_quantity >= item["max_quantity"]:
            print(f"You can only carry up to {item['max_quantity']} {item['name']}(s).")
        # Weight Check
        elif calculate_weight(loadout) + item["weight"] > weightLimit:
            print("Adding this item would exceed the weight limit. Please choose another or remove an item")
        # If checks pass, item is added to loadout
        else:
            loadout.append(item)
            print(item["name"], "added to your loadout.")

    # If input is not a vaild number, user is notified and sent back to the home screen 
    except ValueError:
        print("Please enter a valid number.")


# Functions to remove item from loadout

def remove_item(loadout, weightLimit):
    # Checks if loadout is empty
    if len(loadout) == 0:
        print("\nYour loadout is empty.")
        return

    # Display current loadout for user to look through to decide 
    display_loadout(loadout, weightLimit)

    # A try except block is necessary to catch if the user enters something other than a valid number like a string 
    try:
        choice = int(input("\nChoose an item to remove: "))
        # If the user inputted a number, check if its out of range for the number of supplies in the current loadout
        if choice < 1 or choice > len(loadout):
            print("Invalid item selection.")
            return
        
        # Gets the name of the item in the loadout and removes it using .pop()
        removed_item = loadout.pop(choice - 1)
        print(removed_item["name"], "removed from your loadout.")
    # If input is not a vaild number, user is notified and sent back to the home screen 
    except ValueError:
        print("Please enter a valid number.")


# Clear current loadout

def clear_loadout(loadout):
    # Check for if loadout is empty
    if len(loadout) == 0:
        print("\nYour loadout is already empty.")
    else:
        # Checks with user if they want to clear the loadout
        confirm = input("\nAre you sure you want to clear your loadout? (y/n): ")

        if confirm.lower() == "y":
            loadout.clear()
            print("\nYour loadout has been cleared.")
        else:
            print("\nClear cancelled. Your loadout is unchanged.")


# Choose a survival scenario

def choose_scenario():
    # Prints all scenarios options 
    print("\n===== CHOOSE A SCENARIO =====")
    print("1. Zombie Outbreak")
    print("2. Nuclear Fallout")
    print("3. Wilderness Survival")
    print("4. Deserted Island")
    print("5. Arctic Survival")

    # Asks user what scenario they want and returns the scenario name dependant on their choice
    choice = input("\nChoose a scenario: ")

    if choice == "1":
        return "Zombie Outbreak"
    elif choice == "2":
        return "Nuclear Fallout"
    elif choice == "3":
        return "Wilderness Survival"
    elif choice == "4":
        return "Deserted Island"
    elif choice == "5":
        return "Arctic Survival"
    else:
        print("Invalid scenario.")
        return None


# Scenario scoring multipliers

def get_multipliers():
    # Multiplier dictionary that increases score based on what category the item is in.
    multipliers = {
        "Zombie Outbreak": {"Food": 1.2, "Medical": 1.5, "Shelter": 1.0, "Tools": 1.2, "Defense": 2.0},
        "Nuclear Fallout": {"Food": 1.5, "Medical": 2.0, "Shelter": 1.2, "Tools": 1.3, "Defense": 1.1},
        "Wilderness Survival": {"Food": 1.5, "Medical": 1.4, "Shelter": 2.0, "Tools": 1.5, "Defense": 1.0},
        "Deserted Island": {"Food": 2.0, "Medical": 1.2, "Shelter": 1.5, "Tools": 1.8, "Defense": 0.5},
        "Arctic Survival": {"Food": 1.9, "Medical": 1.2, "Shelter": 2.5, "Tools": 1.3, "Defense": 0.6}
    }

    return multipliers


# Calculate survival score

def calculate_score(loadout, scenario):
    # Gets dictionary of multipliers
    multipliers = get_multipliers()
    total_score = 0

    # Goes through each item in the loadout and applies the multiplier to the total score
    for item in loadout:
        category = item["category"]
        bonus = item["bonus"]
        multiplier = multipliers[scenario][category]

        total_score += bonus * multiplier

    return round(total_score, 2)


# Determine survival readiness rank

def get_survival_rank(score):
    # Takes in the total score of the loadout and ranks it via comparing it to set values
    if score < 50:
        return "Unprepared", "Your loadout has very few useful supplies."
    elif score < 100:
        return "Low Readiness", "You have some basic supplies, but there are major gaps."
    elif score < 175:
        return "Prepared", "You have a decent selection of supplies for this scenario."
    elif score < 250:
        return "Well Prepared", "You have a strong selection of supplies for this scenario."
    else:
        return "Highly Prepared", "Your loadout has an extensive selection of useful supplies."


# Generate a random scenario event based on the player's items
def get_scenario_event(loadout, scenario):
    # nested dictionary of events
    events = {
        "Zombie Outbreak": [{"name": "Horde Ambush", "needed": ["Compound Bow", "Machete"], "penalty": -45}, {"name": "City Blackout", "needed": ["Flashlight", "Portable Radio"], "penalty": -10}],
        "Nuclear Fallout": [{"name": "Contaminated Water", "needed": ["Water Purification Tablets", "Water Jug"], "penalty": -55}, {"name": "Radiation Sickness", "needed": ["First Aid Kit", "Painkillers"], "penalty": -65}],
        "Wilderness Survival": [{"name": "Sudden Downpour", "needed": ["Tent", "Tarp & Sticks"], "penalty": -35}, {"name": "Bear Encounter", "needed": ["Bear Spray", "Compound Bow"], "penalty": -80}],
        "Deserted Island": [{"name": "Extreme Heatwave", "needed": ["Water Jug", "Water Purification Tablets"], "penalty": -45}, {"name": "Passing Rescue Ship", "needed": ["Flashlight", "Binoculars"], "penalty": -40}],
        "Arctic Survival": [{"name": "Sub-Zero Blizzard", "needed": ["Sleeping Bag", "Tent"], "penalty": -90}, {"name": "Frostbite Risk", "needed": ["Blanket", "First Aid Kit"], "penalty": -60}]
    }

    # Pick one random event for the chosen scenario
    event = random.choice(events[scenario])

    # Check if the player has any of the helpful items
    best_item = None
    for item in loadout:
        if item["name"] in event["needed"]:
            if best_item is None or item["bonus"] > best_item["bonus"]:
                best_item = item

    # Calculate bonus adjustment using the item's bonus value
    if best_item is not None:
        adjustment = round(best_item["bonus"] * 1.5, 2)
        message = f"You used your {best_item['name']} to handle the {event['name']}! (+{adjustment} bonus points)"
    else:
        adjustment = event["penalty"]
        needed_text = " or ".join(event["needed"])
        message = f"You had no {needed_text} for the {event['name']}. ({adjustment} points)"

    return event["name"], message, adjustment

# Display survival report

def display_survival_report(loadout, scenario):
    # Get the multipliers and initial category score
    multipliers = get_multipliers()
    category_scores = {
        "Food": 0,
        "Medical": 0,
        "Shelter": 0,
        "Tools": 0,
        "Defense": 0
    }
    
    print("\n===== SURVIVAL READINESS REPORT =====")
    print("Scenario:", scenario)
    # Checks if loadout is empty
    if len(loadout) == 0:
        print("\nYour loadout is empty.")
        print("Add supplies to improve your survival readiness.")

    total_score = 0

    print("\n===== ITEM SCORE BREAKDOWN =====")
    # Parses through each item in the loadout and applies the multipliers and bonuses to the total score
    for item in loadout:
        category = item["category"]
        multiplier = multipliers[scenario][category]
        item_score = item["bonus"] * multiplier

        category_scores[category] += item_score
        total_score += item_score
        # Prints each item total points based on the scenario chosen
        print(item["name"], "=", item["bonus"], "x", multiplier, "=", round(item_score, 2), "points")

    # Roll a random scenario event and adjust the total score based on items carried
    event_name, event_message, event_adjustment = get_scenario_event(loadout, scenario)
    total_score = round(total_score + event_adjustment, 2)

    # Prevent the final score from dropping below 0
    if total_score < 0:
        total_score = 0

    # Assigns the rank and explanation variables from the get_survival_rank function and prints the results
    rank, explanation = get_survival_rank(total_score)

    print("\n===== RANDOM SCENARIO EVENT =====")
    print("Event:", event_name)
    print(event_message)

    print("\n===== YOUR RESULTS =====")
    print("Survival Readiness Score:", total_score, "points")
    print("Survival Rank:", rank)
    print(explanation)

    print("\n===== CATEGORY BREAKDOWN =====")

    # Iterates through each category and shows each point total for every category
    for category, score in category_scores.items():
        print(category + ":", round(score, 2), "points")

    print("\n===== WHAT DOES YOUR SCORE MEAN? =====")
    print("Each item has a bonus based on how useful it is.")
    print("The scenario changes how valuable each category is.")
    print("Your item bonus is multiplied by the scenario multiplier.")
    print("All item points are added together to create your score.")

    print("\nYour score is a game rating, not a real survival percentage.")


# Save current loadout
def save_loadout(loadout, scenario):
    data = {
        "items": [item["name"] for item in loadout],
        "scenario": scenario
    }
    # Try Exception block exists to catch any OSError (if file is locked, read only, or is currently being used)
    try:
        with open("loadout.json", "w") as file:
            json.dump(data, file)
        print("Loadout saved successfully!")
    # If the file is read-only for some reason, a OSError will happen.
    except OSError:
        print("Could not save file. Is file being used or read only?")


# Load a saved loadout
def load_loadout(supplies, weightLimit):
    # Try Exception block exists to catch any corrupted/wrong or missing loadout.json files 
    try:
        with open("loadout.json", "r") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            print("Invalid save file.")
            return None, None

        if not isinstance(data.get("items"), list):
            print("Invalid save file.")
            return None, None

        scenario = data.get("scenario")
        # List of scenarios
        scenarios = [
            "Zombie Outbreak",
            "Nuclear Fallout",
            "Wilderness Survival",
            "Deserted Island",
            "Arctic Survival"
        ]
        # Check to see if any scenario is not a scenario in the loadout builder
        if scenario is not None and scenario not in scenarios:
            print("Invalid saved scenario.")
            return None, None

        loadout = []
    
        for name in data["items"]:
            found = False
            
            for item in supplies:
                if item["name"] == name:
                    # Capacity check if saved loadout has too many items in it
                    if item_count(loadout, item["name"]) >= item["max_quantity"]:
                        print(f"Saved loadout exceeds the max limit for {item['name']}.")
                        return None, None
                    # Weight check if saved loadout has too much weight
                    if calculate_weight(loadout) + item["weight"] > weightLimit:
                        print("Saved loadout exceeds weight limit.")
                        return None, None

                    loadout.append(item)
                    found = True
                    break

            if found == False:
                print("An item in the save file could not be found.")
                return None, None

        print("Loadout loaded successfully!")
        return loadout, scenario

    except FileNotFoundError:
        print("No saved loadout found.")
        return None, None

    except (json.JSONDecodeError, TypeError):
        print("Save file is damaged or invalid.")
        return None, None


# Main simulation

def main():
    
    weightLimit, supplies = initialize_game()
    loadout = []
    scenario = None
    print("\nWelcome to the Apocalypse Loadout Simulator!")

    # While menu loop to keep the loadout builder running until the game is exited by user
    while True:
        display_menu()
        choice = input("\nChoose an option: ")
        # Displays supplies menu
        if choice == "1":
            display_supplies(supplies)

        # Displays current loadout
        elif choice == "2":
            display_loadout(loadout, weightLimit)

        # Displays supplies menu and require user to input a supply number they want in their loadout.
        elif choice == "3":
            add_item(supplies, loadout, weightLimit)

        # Displays user's current loadout and require user to input a supply number they want to remove in their loadout.
        elif choice == "4":
            remove_item(loadout, weightLimit)

        # Presents the user with a choice to delete their current loadout or not.
        elif choice == "5":
            clear_loadout(loadout)

        # Displays scenario choice menu
        elif choice == "6":
            selected_scenario = choose_scenario()
            # If the scenario is defined already, the new scenario the user chooses will replace the old scenario
            if selected_scenario is not None:
                scenario = selected_scenario
                print("Scenario selected:", scenario)

        # Runs user's current loadout against a chosen scenario
        elif choice == "7":
            # If user doesnt have a scenario chosen from choice 6, user is put back to the home screen.
            if scenario is None:
                print("Please choose a scenario first.")
            else:
                display_survival_report(loadout, scenario)

        # Saves the user's current loadout to a loadout.json file
        elif choice == "8":
            save_loadout(loadout, scenario)

        # Loads the user's current loadout from loadout.json file
        elif choice == "9":
            loaded_loadout, loaded_scenario = load_loadout(supplies, weightLimit)

            if loaded_loadout is not None:
                loadout = loaded_loadout
                scenario = loaded_scenario
        # If user wishes to exit, this will end the menu loop
        elif choice == "10":
            print("")
            print("Thanks for playing!")
            print("")
            break
        # If no valid number is given from the user, the user is notified they did a misinput.
        else:
            print("That option is not available. Please try again.")

# Inital main loop call
main()
