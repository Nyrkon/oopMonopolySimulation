#map.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports

TileName = [
    "GO",
    "Mediterranean Avenue",
    "Community Chest",
    "Baltic Avenue",
    "Income Tax",
    "Reading Railroad",
    "Oriental Avenue",
    "Chance",
    "Vermont Avenue",
    "Connecticut Avenue",
    "In Jail / Just Visiting",
    "St. Charles Place",
    "Electric Company",
    "States Avenue",
    "Virginia Avenue",
    "Pennsylvania Railroad",
    "St. James Place",
    "Community Chest",
    "Tennessee Avenue",
    "New York Avenue",
    "Free Parking",
    "Kentucky Avenue",
    "Chance",
    "Indiana Avenue",
    "Illinois Avenue",
    "B. & O. Railroad",
    "Atlantic Avenue",
    "Ventnor Avenue",
    "Water Works",
    "Marvin Gardens",
    "Go to Jail",
    "Pacific Avenue",
    "North Carolina Avenue",
    "Community Chest",
    "Pennsylvania Avenue",
    "Short Line",
    "Chance",
    "Park Place",
    "Luxury Tax",
    "Boardwalk",
]

# Klíč slovníku odpovídá indexu políčka na herním plánu (0-39)
# rent: [základní nájem, 1 dům, 2 domy, 3 domy, 4 domy, hotel]
BuildingsData = {
    # Hnědá (Brown)
    1: {
        "name": "Mediterranean Avenue",
        "group": "Brown",
        "price": 60,
        "house_cost": 50,
        "mortgage": 30,
        "rent": [2, 10, 30, 90, 160, 250],
    },
    3: {
        "name": "Baltic Avenue",
        "group": "Brown",
        "price": 60,
        "house_cost": 50,
        "mortgage": 30,
        "rent": [4, 20, 60, 180, 320, 450],
    },
    # Železnice 1
    5: {
        "name": "Reading Railroad",
        "group": "Railroad",
        "price": 200,
        "house_cost": 0,
        "mortgage": 100,
        "rent": [25, 50, 100, 200],  # 1-4 vlastněné železnice
    },
    # Světle modrá (Light Blue)
    6: {
        "name": "Oriental Avenue",
        "group": "Light Blue",
        "price": 100,
        "house_cost": 50,
        "mortgage": 50,
        "rent": [6, 30, 90, 270, 400, 550],
    },
    8: {
        "name": "Vermont Avenue",
        "group": "Light Blue",
        "price": 100,
        "house_cost": 50,
        "mortgage": 50,
        "rent": [6, 30, 90, 270, 400, 550],
    },
    9: {
        "name": "Connecticut Avenue",
        "group": "Light Blue",
        "price": 120,
        "house_cost": 50,
        "mortgage": 60,
        "rent": [8, 40, 100, 300, 450, 600],
    },
    # Růžová (Pink)
    11: {
        "name": "St. Charles Place",
        "group": "Pink",
        "price": 140,
        "house_cost": 100,
        "mortgage": 70,
        "rent": [10, 50, 150, 450, 625, 750],
    },
    # Služba 1 (Utility)
    12: {
        "name": "Electric Company",
        "group": "Utility",
        "price": 150,
        "house_cost": 0,
        "mortgage": 75,
        "rent_multipliers": [4, 10],  # 4x hod při 1 vlastněné, 10x při obou
    },
    13: {
        "name": "States Avenue",
        "group": "Pink",
        "price": 140,
        "house_cost": 100,
        "mortgage": 70,
        "rent": [10, 50, 150, 450, 625, 750],
    },
    14: {
        "name": "Virginia Avenue",
        "group": "Pink",
        "price": 160,
        "house_cost": 100,
        "mortgage": 80,
        "rent": [12, 60, 180, 500, 700, 900],
    },
    # Železnice 2
    15: {
        "name": "Pennsylvania Railroad",
        "group": "Railroad",
        "price": 200,
        "house_cost": 0,
        "mortgage": 100,
        "rent": [25, 50, 100, 200],
    },
    # Oranžová (Orange)
    16: {
        "name": "St. James Place",
        "group": "Orange",
        "price": 180,
        "house_cost": 100,
        "mortgage": 90,
        "rent": [14, 70, 200, 550, 750, 950],
    },
    18: {
        "name": "Tennessee Avenue",
        "group": "Orange",
        "price": 180,
        "house_cost": 100,
        "mortgage": 90,
        "rent": [14, 70, 200, 550, 750, 950],
    },
    19: {
        "name": "New York Avenue",
        "group": "Orange",
        "price": 200,
        "house_cost": 100,
        "mortgage": 100,
        "rent": [16, 80, 220, 600, 800, 1000],
    },
    # Červená (Red)
    21: {
        "name": "Kentucky Avenue",
        "group": "Red",
        "price": 220,
        "house_cost": 150,
        "mortgage": 110,
        "rent": [18, 90, 250, 700, 875, 1050],
    },
    23: {
        "name": "Indiana Avenue",
        "group": "Red",
        "price": 220,
        "house_cost": 150,
        "mortgage": 110,
        "rent": [18, 90, 250, 700, 875, 1050],
    },
    24: {
        "name": "Illinois Avenue",
        "group": "Red",
        "price": 240,
        "house_cost": 150,
        "mortgage": 120,
        "rent": [20, 100, 300, 750, 925, 1100],
    },
    # Železnice 3
    25: {
        "name": "B. & O. Railroad",
        "group": "Railroad",
        "price": 200,
        "house_cost": 0,
        "mortgage": 100,
        "rent": [25, 50, 100, 200],
    },
    # Žlutá (Yellow)
    26: {
        "name": "Atlantic Avenue",
        "group": "Yellow",
        "price": 260,
        "house_cost": 150,
        "mortgage": 130,
        "rent": [22, 110, 330, 800, 975, 1150],
    },
    27: {
        "name": "Ventnor Avenue",
        "group": "Yellow",
        "price": 260,
        "house_cost": 150,
        "mortgage": 130,
        "rent": [22, 110, 330, 800, 975, 1150],
    },
    # Služba 2 (Utility)
    28: {
        "name": "Water Works",
        "group": "Utility",
        "price": 150,
        "house_cost": 0,
        "mortgage": 75,
        "rent_multipliers": [4, 10],
    },
    29: {
        "name": "Marvin Gardens",
        "group": "Yellow",
        "price": 280,
        "house_cost": 150,
        "mortgage": 140,
        "rent": [24, 120, 360, 850, 1025, 1200],
    },
    # Zelená (Green)
    31: {
        "name": "Pacific Avenue",
        "group": "Green",
        "price": 300,
        "house_cost": 200,
        "mortgage": 150,
        "rent": [26, 130, 390, 900, 1100, 1275],
    },
    32: {
        "name": "North Carolina Avenue",
        "group": "Green",
        "price": 300,
        "house_cost": 200,
        "mortgage": 150,
        "rent": [26, 130, 390, 900, 1100, 1275],
    },
    34: {
        "name": "Pennsylvania Avenue",
        "group": "Green",
        "price": 320,
        "house_cost": 200,
        "mortgage": 160,
        "rent": [28, 150, 450, 1000, 1200, 1500],
    },
    # Železnice 4
    35: {
        "name": "Short Line",
        "group": "Railroad",
        "price": 200,
        "house_cost": 0,
        "mortgage": 100,
        "rent": [25, 50, 100, 200],
    },
    # Tmavě modrá (Dark Blue)
    37: {
        "name": "Park Place",
        "group": "Dark Blue",
        "price": 350,
        "house_cost": 200,
        "mortgage": 175,
        "rent": [35, 175, 500, 1100, 1300, 1500],
    },
    39: {
        "name": "Boardwalk",
        "group": "Dark Blue",
        "price": 400,
        "house_cost": 200,
        "mortgage": 200,
        "rent": [50, 200, 600, 1400, 1700, 2000],
    },
}

ActionTiles = {
    0: {
        "name": "GO",
        "action": "pass_go",  # Výběr hotovosti při průchodu/zastavení
        "amount": 200,
    },
    2: {
        "name": "Community Chest",
        "action": "draw_chest",  # Sejmutí karty Pokladna
        "amount": 0,
    },
    4: {
        "name": "Income Tax",
        "action": "pay_tax",  # Povinná platba daně
        "amount": -200,
    },
    7: {
        "name": "Chance",
        "action": "draw_chance",  # Sejmutí karty Šance
        "amount": 0,
    },
    10: {
        "name": "In Jail / Just Visiting",
        "action": "just_visiting",  # Běžná návštěva (pokud hráč není poslán)
        "amount": 0,
    },
    17: {
        "name": "Community Chest",
        "action": "draw_chest",
        "amount": 0,
    },
    20: {
        "name": "Free Parking",
        "action": "free_parking",  # Odpočinkové pole bez finanční akce
        "amount": 0,
    },
    22: {
        "name": "Chance",
        "action": "draw_chance",
        "amount": 0,
    },
    30: {
        "name": "Go to Jail",
        "action": "go_to_jail",  # Okamžitý přesun na index 10 do vězení
        "amount": 0,
    },
    33: {
        "name": "Community Chest",
        "action": "draw_chest",
        "amount": 0,
    },
    36: {
        "name": "Chance",
        "action": "draw_chance",
        "amount": 0,
    },
    38: {
        "name": "Luxury Tax",
        "action": "pay_tax",  # Povinná platba luxusní daně
        "amount": -100,
    },
}