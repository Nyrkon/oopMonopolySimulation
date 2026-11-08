#cards.py
#Vojtech Mudra 8.11.2026

#oopMonopolySimulation

#Imports


ComunityChestCards = [
    {
        "id": 1,
        "text": "Advance to GO (Collect $200)",
        "action": "move_exact",
        "target": 0,
        "collect_go": True,
    },
    {
        "id": 2,
        "text": "Bank error in your favor. Collect $200",
        "action": "money",
        "amount": 200,
    },
    {
        "id": 3,
        "text": "Doctor's fee. Pay $50",
        "action": "money",
        "amount": -50,
    },
    {
        "id": 4,
        "text": "From sale of stock you get $50",
        "action": "money",
        "amount": 50,
    },
    {
        "id": 5,
        "text": "Get Out of Jail Free",
        "action": "jail_free",
    },
    {
        "id": 6,
        "text": "Go to Jail. Go directly to jail, do not pass GO, do not collect $200",
        "action": "jail",
        "target": 10,
    },
    {
        "id": 7,
        "text": "Holiday fund matures. Receive $100",
        "action": "money",
        "amount": 100,
    },
    {
        "id": 8,
        "text": "Income tax refund. Collect $20",
        "action": "money",
        "amount": 20,
    },
    {
        "id": 9,
        "text": "It is your birthday. Collect $10 from every player",
        "action": "players_pay",
        "amount": 10,  # Každý protihráč zaplatí 10 $
    },
    {
        "id": 10,
        "text": "Life insurance matures. Collect $100",
        "action": "money",
        "amount": 100,
    },
    {
        "id": 11,
        "text": "Pay hospital fees of $100",
        "action": "money",
        "amount": -100,
    },
    {
        "id": 12,
        "text": "Pay school fees of $50",
        "action": "money",
        "amount": -50,
    },
    {
        "id": 13,
        "text": "Receive $25 consultancy fee",
        "action": "money",
        "amount": 25,
    },
    {
        "id": 14,
        "text": "You are assessed for street repairs. $40 per house, $115 per hotel",
        "action": "repairs",
        "house_cost": 40,
        "hotel_cost": 115,
    },
    {
        "id": 15,
        "text": "You have won second prize in a beauty contest. Collect $10",
        "action": "money",
        "amount": 10,
    },
    {
        "id": 16,
        "text": "You inherit $100",
        "action": "money",
        "amount": 100,
    },
]

ChanceCards = [
    {
        "id": 1,
        "text": "Advance to GO (Collect $200)",
        "action": "move_exact",
        "target": 0,
        "collect_go": True,
    },
    {
        "id": 2,
        "text": "Advance to Illinois Avenue. If you pass GO, collect $200",
        "action": "move_exact",
        "target": 24,
        "collect_go": True,
    },
    {
        "id": 3,
        "text": "Advance to St. Charles Place. If you pass GO, collect $200",
        "action": "move_exact",
        "target": 11,
        "collect_go": True,
    },
    {
        "id": 4,
        "text": "Advance to the nearest Utility. If unowned, you may buy it. If owned, throw dice and pay owner 10 times the amount thrown.",
        "action": "move_nearest",
        "group": "Utility",  # Index 12 nebo 28
        "rent_multiplier": 10,
    },
    {
        "id": 5,
        "text": "Advance to the nearest Railroad and pay owner twice the rental to which they are entitled. If unowned, you may buy it.",
        "action": "move_nearest",
        "group": "Railroad",  # Index 5, 15, 25 nebo 35
        "rent_multiplier": 2,  # Dvojnásobek běžného nájmu
    },
    {
        "id": 6,
        "text": "Advance to the nearest Railroad and pay owner twice the rental to which they are entitled. If unowned, you may buy it.",
        "action": "move_nearest",
        "group": "Railroad",
        "rent_multiplier": 2,
    },
    {
        "id": 7,
        "text": "Bank pays you dividend of $50",
        "action": "money",
        "amount": 50,
    },
    {
        "id": 8,
        "text": "Get Out of Jail Free",
        "action": "jail_free",
    },
    {
        "id": 9,
        "text": "Go Back 3 Spaces",
        "action": "move_relative",
        "steps": -3,
        "collect_go": False,
    },
    {
        "id": 10,
        "text": "Go to Jail. Go directly to jail, do not pass GO, do not collect $200",
        "action": "jail",
        "target": 10,
    },
    {
        "id": 11,
        "text": "Make general repairs on all your property. For each house pay $25, for each hotel pay $100",
        "action": "repairs",
        "house_cost": 25,
        "hotel_cost": 100,
    },
    {
        "id": 12,
        "text": "Speeding fine. Pay $15",
        "action": "money",
        "amount": -15,
    },
    {
        "id": 13,
        "text": "Take a trip to Reading Railroad. If you pass GO, collect $200",
        "action": "move_exact",
        "target": 5,
        "collect_go": True,
    },
    {
        "id": 14,
        "text": "Advance to Boardwalk",
        "action": "move_exact",
        "target": 39,
        "collect_go": False,
    },
    {
        "id": 15,
        "text": "You have been elected Chairman of the Board. Pay each player $50",
        "action": "pay_players",
        "amount": 50,  # Hráč zaplatí 50 $ každému soupeři
    },
    {
        "id": 16,
        "text": "Your building loan matures. Collect $150",
        "action": "money",
        "amount": 150,
    },
]