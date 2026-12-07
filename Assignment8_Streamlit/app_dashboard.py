# Task 4: Mini Dashboard
# Run with: python -m streamlit run app_dashboard.py

import streamlit as st

# 1. Title + Description
st.title("Simple Sales Dashboard")
st.write("Select a month to see its sales, and compare all months in the chart below.")

# 2. Selectbox with months
months = ["January", "February", "March", "April"]
selected_month = st.selectbox("Select a month:", months)

# 3. Static dictionary of monthly sales
sales = {
    "January": 1200,
    "February": 1500,
    "March": 900,
    "April": 2000,
}

# 4. Display selected month's sales
st.metric(label=f"Sales in {selected_month}", value=sales[selected_month])

# 5. Bar chart of all months
st.subheader("Monthly Sales")
st.bar_chart(list(sales.values()))
st.caption("Bars in order: " + ", ".join(months))
