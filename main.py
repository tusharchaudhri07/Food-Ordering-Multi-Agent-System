import streamlit as st
from graph import graph

st.set_page_config(
    page_title="Food Ordering Multi-Agent AI",
    page_icon="🍔",
    layout="wide"
)

st.title("🍔 Food Ordering Multi-Agent System")
st.markdown("Built using LangGraph Multi-Agent Architecture")

query = st.text_input(
    "Enter your food request",
    placeholder="Example: Show me food under 300"
)

if st.button("Get Recommendations"):

    if not query:
        st.warning("Please enter a food request.")
    else:

        with st.spinner("Agents are processing your request..."):

            result = graph.invoke(
                {
                    "query": query
                }
            )

        st.success("Recommendations Ready!")

        recommendations = result.get(
            "recommendations",
            []
        )

        budget = result.get(
            "budget",
            0
        )

        total_bill = result.get(
            "total_bill",
            0
        )

        st.subheader("Budget")

        st.info(f"₹ {budget}")

        st.subheader("Recommended Food Items")

        if recommendations:

            for item in recommendations:

                st.card = st.container()

                with st.card:

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.write(
                            f"**{item['name']}**"
                        )

                    with col2:
                        st.write(
                            f"Category: {item['category']}"
                        )

                    with col3:
                        st.write(
                            f"Price: ₹{item['price']}"
                        )

        else:
            st.error(
                "No food items found within your budget."
            )

        st.subheader("Estimated Bill")

        st.success(
            f"💰 ₹ {total_bill:.2f}"
        )