def billing_agent(state):

    recommendations = state["recommendations"]

    if recommendations:

        price = recommendations[0]["price"]

        gst = price * 0.05

        total = price + gst

    else:
        total = 0

    return {
        "total_bill": total
    }