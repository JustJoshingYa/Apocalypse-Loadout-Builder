import json
# Initialize game settings
def initialize_game():
    # Weight Limit (lbs)
    weightLimit = 50

    # Initial supplies list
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
        {"name": "Binoculars", "category": "Defense", "weight": 1.5, "bonus": 6, "durability": 20, "max_quantity": 1},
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

    for i, item in enumerate(supplies, 1):
        print(f"{i}. {item['name']} - {item['weight']} lbs (Max: {item['max_quantity']})")


# Calculate total weight

def calculate_weight(loadout):
    totalWeight = 0

    for item in loadout:
        totalWeight += item["weight"]

    return round(totalWeight, 2)


# Display current loadout

def display_loadout(loadout, weightLimit):
    print("\n===== YOUR LOADOUT =====")

    if len(loadout) == 0:
        print("Your loadout is empty.")
    else:
        for i, item in enumerate(loadout, 1):
            print(i, item["name"], "-", item["weight"], "lbs")

    totalWeight = calculate_weight(loadout)

    print("\nTotal Weight:", totalWeight, "lbs")
    print("Weight Limit:", weightLimit, "lbs")
    print("Remaining Weight:", round(weightLimit - totalWeight, 2), "lbs")


# Add item to loadout

def add_item(supplies, loadout, weightLimit):
    display_supplies(supplies)

    try:
        choice = int(input("\nChoose an item to add: "))

        if choice < 1 or choice > len(supplies):
            print("Invalid item selection.")
            return

        item = supplies[choice - 1]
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

    except ValueError:
        print("Please enter a valid number.")


# Functions to remove item from loadout

def remove_item(loadout, weightLimit):
    if len(loadout) == 0:
        print("\nYour loadout is empty.")
        return

    display_loadout(loadout, weightLimit)

    try:
        choice = int(input("\nChoose an item to remove: "))

        if choice < 1 or choice > len(loadout):
            print("Invalid item selection.")
            return

        removedItem = loadout.pop(choice - 1)
        print(removedItem["name"], "removed from your loadout.")

    except ValueError:
        print("Please enter a valid number.")


# Clear current loadout

def clear_loadout(loadout):
    # Check for if loadout is empty
    if len(loadout) == 0:
        print("\nYour loadout is already empty.")
    else:
        confirm = input("\nAre you sure you want to clear your loadout? (y/n): ")

        if confirm.lower() == "y":
            loadout.clear()
            print("\nYour loadout has been cleared.")
        else:
            print("\nClear cancelled. Your loadout is unchanged.")


# Choose a survival scenario

def choose_scenario():
    print("\n===== CHOOSE A SCENARIO =====")
    print("1. Zombie Outbreak")
    print("2. Nuclear Fallout")
    print("3. Wilderness Survival")
    print("4. Deserted Island")
    print("5. Arctic Survival")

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
    multipliers = get_multipliers()
    totalScore = 0

    for item in loadout:
        category = item["category"]
        bonus = item["bonus"]
        multiplier = multipliers[scenario][category]

        totalScore += bonus * multiplier

    return round(totalScore, 2)


# Determine survival readiness rank

def get_survival_rank(score):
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


# Display survival readiness report

def display_survival_report(loadout, scenario):
    multipliers = get_multipliers()
    categoryScores = {
        "Food": 0,
        "Medical": 0,
        "Shelter": 0,
        "Tools": 0,
        "Defense": 0
    }

    print("\n===== SURVIVAL READINESS REPORT =====")
    print("Scenario:", scenario)

    if len(loadout) == 0:
        print("\nYour loadout is empty.")
        print("Add supplies to improve your survival readiness.")

    totalScore = 0

    print("\n===== ITEM SCORE BREAKDOWN =====")

    for item in loadout:
        category = item["category"]
        multiplier = multipliers[scenario][category]
        itemScore = item["bonus"] * multiplier

        categoryScores[category] += itemScore
        totalScore += itemScore

        print(item["name"], "=", item["bonus"], "x", multiplier, "=", round(itemScore, 2), "points")

    totalScore = round(totalScore, 2)

    rank, explanation = get_survival_rank(totalScore)

    print("\n===== YOUR RESULTS =====")
    print("Survival Readiness Score:", totalScore, "points")
    print("Survival Rank:", rank)
    print(explanation)

    print("\n===== CATEGORY BREAKDOWN =====")

    for category, score in categoryScores.items():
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

    with open("loadout.json", "w") as file:
        json.dump(data, file)

    print("Loadout saved successfully!")


# Load a saved loadout

def load_loadout(supplies, weightLimit):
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

        scenarios = [
            "Zombie Outbreak",
            "Nuclear Fallout",
            "Wilderness Survival",
            "Deserted Island",
            "Arctic Survival"
        ]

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

    while True:
        display_menu()
        choice = input("\nChoose an option: ")

        if choice == "1":
            display_supplies(supplies)

        elif choice == "2":
            display_loadout(loadout, weightLimit)

        elif choice == "3":
            add_item(supplies, loadout, weightLimit)

        elif choice == "4":
            remove_item(loadout, weightLimit)

        elif choice == "5":
            clear_loadout(loadout)

        elif choice == "6":
            selectedScenario = choose_scenario()

            if selectedScenario is not None:
                scenario = selectedScenario
                print("Scenario selected:", scenario)

        elif choice == "7":
            if scenario is None:
                print("Please choose a scenario first.")
            else:
                display_survival_report(loadout, scenario)

        elif choice == "8":
            save_loadout(loadout, scenario)

        elif choice == "9":
            loadedLoadout, loadedScenario = load_loadout(supplies, weightLimit)

            if loadedLoadout is not None:
                loadout = loadedLoadout
                scenario = loadedScenario

        elif choice == "10":
            print("")
            print("Thanks for playing!")
            print("")
            break

        else:
            print("That option is not available. Please try again.")


main()
