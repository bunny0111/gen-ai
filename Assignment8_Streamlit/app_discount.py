# Task 2: Price Calculator
# Run with: python -m streamlit run app_discount.py

import streamlit as st

st.title("Price Calculator")

# 1. Product price (number input)
price = st.number_input("Enter product price:", min_value=0.0, value=1000.0, step=100.0)

# 2. Discount percentage (slider from 0 to 50%)
discount = st.slider("Select discount (%):", min_value=0, max_value=50, value=10)

# 3. Calculate on button click
if st.button("Calculate"):
    if price <= 0:
        st.error("Please enter a price greater than 0.")
    else:
        discount_amount = price * discount / 100
        final_price = price - discount_amount

        # 4. Show result using st.success()
        st.success(
            f"Original Price: {price:.2f}  \n"
            f"Discount: {discount}%  \n"
            f"Final Price: {final_price:.2f}"
        )

        # Extra: comparison table (simple list of lists)
        st.table([
            ["Before", "After"],
            [f"{price:.2f}", f"{final_price:.2f}"],
        ])
