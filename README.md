# Apocalypse Loadout Builder

## Application Purpose

Apocalypse Loadout Builder is a command-line Python simulation where users build their ideal survival loadout to survive a chosen disaster scenario. Users choose from a catalog of supplies while staying within a 50 lb carry-weight limit and quantity restrictions, then the program calculates how well the loadout does against any of the 5 scenarios and its random event. The program is designed for fans of survival games who want to test and build the best loadout and get the highest score.

## Team 8's Members
* Josh Vinod 
* William Strauss
* Aaron Hemby

## Approved Features

* **Preloaded Supply Catalog:** Includes 19 survival items across five categories. Each item is defined with a weight, survival bonus, durability value, and maximum carry quantity.

* **Loadout Management:** Users can view all available supplies, view their current loadout (with total weight, weight limit, and remaining capacity), add items, remove individual items, or clear the entire loadout with only a couple of inputs.

* **Weight and Quantity Restrictions:** The builder prevents users from exceeding the 50 lb weight limit or carrying more than an item's allowed max quantity, while handling invalid or out-of-range menu inputs.

* **Disaster Scenarios:** Supports 5 unique scenarios which apply category multipliers to item bonuses. When ran, a random scenario event will happen. If the user's loadout includes a helpful item, a bonus is earned. If no helpful items are present, a penalty is awarded.

* **Survival Report:** Calculates a survival score and assigns a readiness rank from Unprepared to Highly Prepared. The report will show an item-by-item and category-by-category point breakdown.

* **Save and Load Persistence:** Saves the active loadout and selected scenario to loadout.json and reloads them on demand with validation for missing files, corrupted JSON, invalid scenarios or items, quantity caps, and weight limits.

## Python Version

* **Python 3.12.1**

## Run Command

```
python3 Apocalpyse_Loadout_BuilderV1.py

```

## File Descriptions

* `Apocalpyse_Loadout_BuilderV1.py` — Main program

* `loadout.json` — Main save file automatically created in the same directory as the main program when saving a loadout.

* `README.md` — Project documentation covering purpose, features, setup, usage, and limitations.

## Usage Instructions

1. Open a terminal in the project directory and run:

   ```
   python Apocalpyse_Loadout_BuilderV1.py
   
   ```

2. Enter a number (1 – 10) from the main menu to perform an action:

   * **1. View Supplies:** Lists all 19 available items with their weights and maximum quantities.

   * **2. View Loadout:** Shows the items currently in the user's loadout along with total weight, weight limit (50 lbs), and remaining weight.

   * **3. Add Item:** Displays the supply list and prompts the user to enter an item number to add.

   * **4. Remove Item:** Displays the user's current loadout and prompts the user to enter an item number to remove.

   * **5. Clear Loadout:** Prompts for confirmation before emptying the selected loadout.

   * **6. Choose Scenario:** Lets the user select one of the five disaster scenarios.

   * **7. Check Survival Readiness:** Generates the survival report for the user's current loadout and chosen scenario (a scenario must be selected first). A random scenario event will be run as well which will adjust the score based on the user's items, and displays the final rank.

   * **8. Save Loadout:** Saves the user's current items and selected scenario to loadout.json.

   * **9. Load Loadout:** Restores a previously saved loadout and scenario from loadout.json.

   * **10. Exit:** Closes the program.

## Known Limitations

* **Single Save Slot:** Saving always overwrites loadout.json. Multiple named save files are not supported.

* **Durability Not Used in Scoring:** Durability was planned to be added but due to time constrains, the functionality was dropped. Durability is not currently factored into the readiness score.

* **Randomized Scoring:** When running a scenario, the program rolls a random scenario event each time, so running Option 7 multiple times with the same loadout can produce different scores. There is currently no option to disable random events or set a fixed seed.

* **One Scenario at a Time:** Only a single scenario can be tested at a time.

* **Hardcoded Catalog and Limit:** The 50 lb weight limit, supply list, and scenarios are hardcoded; Custom items and spawn locations were implemented.
