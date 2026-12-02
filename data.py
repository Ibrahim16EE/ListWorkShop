import random
import numpy as np

def get_temperatures():
    temperatures = [12, 18, 30, 48, 72, 15, 25]
    return temperatures

def get_cities():
    cities = ["Gothenburg", "Los Angeles", "Madrid", "London", "Berlin"]
    return cities


def get_games():
    games = ["Fortnite", "GTA", "FIFA", "Battlefield", "Roblox"]
    return games



def get_shopping_list():
    shopping_list = ["Milk", "Bread", "Eggs"]

    shopping_list.append("Chocolate")
    shopping_list.append("Ice cream")
    shopping_list.insert(1, "Butter")

    shopping_list.remove("Bread")
    shopping_list.pop()

    return shopping_list

def get_scores():
    scores = [35, 72, 48, 24, 67, 21, 42, 90]

    return scores


def collect_scores():
    scores = []

    for i in range(5):
        score = int(input("Skriv in en poang!"))
        scores.append(score)

    return scores

def get_events():
    events = [
        "Du vinner en fotbollsmatch!",
        "Du hittar en gammal dator med hemliga filer.",
        "Du får en ny gamingdator!",
        "Du upptäcker en hemligplats i ett spel.",
        "Du får chansen att skapa ett eget datorspel."
    ]
    return events

                
    


def get_rewards():
    rewards = [
        "Energisköld",
        "Medkit",
        "Rymdmat",
        "SpecialMynt",
        "RymdNyckel",
    ]

    return rewards


def roll_dice():
    rolls = []

    for i in range(100):
        number = random.randint(1, 6)
        rolls.append(number)

    return rolls



def get_players():
    players = []
    for i in range(5):
        name = input("Skriv in ett namn på en spelare:").strip()
        players.append(name)


    return players
                       





def get_heights():
    heights = np.random.uniform(150,200,10000)

    return heights.tolist()


def get_ages():
    ages = np.random.randint(16, 20, 10000)
    return ages.tolist()
