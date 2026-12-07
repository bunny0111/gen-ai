# Task 3: Product Form
# Run with: python -m streamlit run app_product_form.py

import streamlit as st

st.title("Product Form")
st.write("Fill in the product details in the sidebar and click **Add Product**.")

# 1. Inputs in the sidebar
st.sidebar.header("Product Details")
product_name = st.sidebar.text_input("Product Name")
category = st.sidebar.selectbox(
    "Category",
    ["Electronics", "Clothing", "Groceries", "Books", "Home & Kitchen"],
)
price = st.sidebar.number_input("Price", min_value=0.0, step=10.0)

# 2. On button click, show a success message and the product details
if st.sidebar.button("Add Product"):
    if product_name.strip() == "":
        st.error("Please enter a product name.")
    elif price <= 0:
        st.error("Please enter a price greater than 0.")
    else:
        st.success(f"Product '{product_name}' added successfully!")

        st.subheader("Product Details")
        st.write(f"**Name:** {product_name}")
        st.write(f"**Category:** {category}")
        st.write(f"**Price:** ₹{price:.2f}")
