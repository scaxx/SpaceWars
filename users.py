import json
import datetime

def loadUsers():

    try:

        with open("users.json") as users:

            usersDict = json.load(users)

    except (FileNotFoundError, json.JSONDecodeError):

        return {}

    return usersDict

def saveUsers(usersDict):

    with open("users.json", "w") as users:

        json.dump(usersDict, users)

def userExists(username, users):

    return username in users

def createUser(username, users):
        
    users[username] = ({
        "totalCoins" : 0,
        "unlockedSkins" : ["default"],
        "equippedSkin": "default",
        "unlockedBackgrounds" : ["default"],
        "equippedBackground": "default",
        "scores": []
    })

def updateUserStats(username, users, coins, time, points):

    users[username]["totalCoins"] += coins

    newGame = {
        "date": str(datetime.date.today()),
        "time": time,
        "points": points
    }

    users[username]["scores"].append(newGame)

def rankingSort(users):

    activeUsers = []

    for username, data in users.items():

        #La lista de partidas no está vacía
        if data["scores"]:

            bestGame = max(data["scores"], key = lambda game: (game["points"], game["time"]))

            activeUsers.append({
                "username": username, 
                "score": bestGame["points"],
                "time": round(bestGame["time"], 2),
                "date": bestGame["date"]
            })

    sortedR = sorted (

        activeUsers, key = lambda x: (x["score"], x["time"]), reverse = True

    )

    return sortedR[:10]

def addCoins(username, users, coins):

    users[username]["totalCoins"] += coins

def buyShip(username, users, shipKey, price):

    if shipKey in users[username]["unlockedSkins"] or price > users[username]["totalCoins"]:
        
        return False
    
    else:

        users[username]["unlockedSkins"].append(shipKey)
        users[username]["totalCoins"] -= price
        return True

def equipShip(username, users, shipKey):

    if shipKey not in users[username]["unlockedSkins"]:

        return False

    users[username]["equippedSkin"] = shipKey
    return True