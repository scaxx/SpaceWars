ships = {
    "default": {"name": "Green", "price": 0, "file": "assets/ships/default.png"},
    "blue": {"name": "Blue Jet", "price": 5, "file": "assets/ships/blue.png"},
    "red": {"name": "Red", "price": 10, "file": "assets/ships/red.png"},
    "blue_long": {"name": "Blue Cruiser", "price": 15, "file": "assets/ships/blue_long.png"},
    "black_long": {"name": "Black Cruiser", "price": 15, "file": "assets/ships/black_long.png"},
    "black_purple": {"name": "Black Interceptor", "price": 20, "file": "assets/ships/black_purple.png"},
}

backgrounds = {
    "default": {"name": "Space Sky", "price": 0, "file": "assets/backgrounds/default.jpeg"},
    "bg1": {"name": "Far Away Galaxy", "price": 3, "file": "assets/backgrounds/background1.jpeg"},
    "bg2": {"name": "Blue Sky", "price": 8, "file": "assets/backgrounds/background2.jpeg"},
    "bg3": {"name": "Pink Galaxy", "price": 12, "file": "assets/backgrounds/background3.jpeg"},
    "bg4": {"name": "Nebula", "price": 15, "file": "assets/backgrounds/background4.jpeg"},
    "bg5": {"name": "Lonely Planet", "price": 20, "file": "assets/backgrounds/background5.jpeg"},
    "bg6": {"name": "Colorful Galaxy", "price": 18, "file": "assets/backgrounds/background6.jpeg"},
    "bg7": {"name": "Bright Star", "price": 8, "file": "assets/backgrounds/background7.jpeg"},
    "bg8": {"name": "That Galaxy", "price": 16, "file": "assets/backgrounds/background8.jpeg"},
}

shipKeys = list(ships.keys())
backgroundKeys = list(backgrounds.keys())

shopItems = []

for key in ships:

    shopItems.append(("ship", key))

for key in backgrounds:

    shopItems.append(("background", key))