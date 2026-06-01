from langgraph.graph import StateGraph

from state import OrderState

from agents.customer_agent import customer_agent
from agents.menu_agent import menu_agent
from agents.recommendation_agent import recommendation_agent
from agents.billing_agent import billing_agent

builder = StateGraph(OrderState)

builder.add_node("customer", customer_agent)
builder.add_node("menu", menu_agent)
builder.add_node("recommend", recommendation_agent)
builder.add_node("billing", billing_agent)

builder.set_entry_point("customer")

builder.add_edge("customer", "menu")
builder.add_edge("menu", "recommend")
builder.add_edge("recommend", "billing")

graph = builder.compile()