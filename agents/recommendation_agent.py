def recommendation_agent(state):

    recommendations = state["recommendations"]

    top_items = recommendations[:3]

    return {
        "recommendations": top_items
    }