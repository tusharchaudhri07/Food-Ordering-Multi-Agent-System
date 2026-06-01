from typing import TypedDict

class OrderState(TypedDict):
    query: str
    food_type: str
    budget: int
    recommendations: list
    total_bill: float