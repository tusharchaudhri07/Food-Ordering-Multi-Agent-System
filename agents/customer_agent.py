import re

def customer_agent(state):

    query = state["query"]

    budget_match = re.search(r"\d+", query)

    budget = int(budget_match.group()) if budget_match else 500

    return {
        "food_type": "veg",
        "budget": budget
    }