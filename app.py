from graph import graph

query = input("Enter your food request: ")

result = graph.invoke(
    {
        "query": query
    }
)

print(result)