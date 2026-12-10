# Init game settings 
# Weight Limit (lbs)
weightLimit = 50
# Inital supplies list
supplies = [
    # Water & Food
    {"name": "Water Jug", "category": "Food", "weight": 8.3, "bonus": 20, "durability": None},
    {"name": "Can of Beans", "category": "Food", "weight": 1.0, "bonus": 5, "durability": None},
    {"name": "Energy Bar", "category": "Food", "weight": 0.15, "bonus": 3, "durability": None},

    # Medical
    {"name": "First Aid Kit", "category": "Medical", "weight": 2.5, "bonus": 18, "durability": None},
    {"name": "Painkillers", "category": "Medical", "weight": 0.3, "bonus": 12, "durability": None},
    {"name": "Water Purification Tablets", "category": "Medical", "weight": 0.1, "bonus": 10, "durability": None},
    {"name": "Bandages", "category": "Medical", "weight": 0.5, "bonus": 6, "durability": None},

    # Shelter
    {"name": "Tent", "category": "Shelter", "weight": 4.0, "bonus": 15, "durability": 15},
    {"name": "Sleeping Bag", "category": "Shelter", "weight": 3.0, "bonus": 12, "durability": 20},
    {"name": "Tarp & Sticks", "category": "Shelter", "weight": 1.5, "bonus": 8, "durability": 10},
    {"name": "Blanket", "category": "Shelter", "weight": 0.2, "bonus": 5, "durability": 2},

    # Tools
    {"name": "Duct Tape", "category": "Tools", "weight": 0.5, "bonus": 4, "durability": 5},
    {"name": "Binoculars", "category": "Defense", "weight": 1.5, "bonus": 6, "durability": 20},

    # Weapons
    {"name": "Crowbar", "category": "Defense", "weight": 4.5, "bonus": 8, "durability": 25},
    {"name": "Bear Spray", "category": "Defense", "weight": 0.3, "bonus": 5, "durability": 3},
]
# Store generation gets added later
store = []