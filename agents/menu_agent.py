import json

def menu_agent(state):

    with open("data/menu.json","r") as f:
        menu = json.load(f)

    budget = state["budget"]

    available = []

    for item in menu:

        if item["price"] <= budget:

            available.append(item)

    return {
        "recommendations": available
    }