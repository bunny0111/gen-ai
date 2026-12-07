# Assignment 8: Streamlit (Basic App Building)

## Problem Statement
You are working as a Junior Python Developer and the company wants to build simple
internal dashboards using Streamlit. Your task is to create clean, simple Streamlit apps
that use user inputs, display outputs, and create interactive UI components.

**This assignment focuses ONLY on:**
- Creating Streamlit apps
- Text input, number input, buttons, selectbox, sidebar
- Displaying results using `st.write`, `st.success`, `st.error`, `st.table`
- Simple calculations & visual display
- NO advanced topics such as authentication, sessions, API calls, or dataframes (beyond simple lists)
- Keep it beginner-friendly.

## Restrictions
- DO NOT use sessions, APIs, file uploaders, or databases.
- Keep the UI simple and clean.
- Focus on understanding how Streamlit components work together.

---

## Task 1: Basic Streamlit App (`app_basic.py`) — ✅ Done
Create a basic Streamlit app that:
1. Displays a title: "Welcome to Streamlit!"
2. Shows a text input box for entering your name.
3. When user clicks a button "Greet Me", display: "Hello, <name>!"

**Use:**
- `st.title()`
- `st.text_input()`
- `st.button()`
- `st.write()`

---

## Task 2: Price Calculator (`app_discount.py`) — ✅ Done
Build a simple price calculator app that:
1. Takes product price (number input)
2. Takes discount percentage (slider from 0 to 50%)
3. On button click, calculates discounted price
4. Shows result using `st.success()`

**Example:**
```
Original Price: 1000
Discount: 10%
Final Price: 900
```

**Extra (optional):** Show comparison in a small table: `Before | After`
(Use `st.table()` with a simple list of lists.) — ✅ Done

---

## Task 3: Product Form (`app_product_form.py`) — ✅ Done
Create a simple form UI:
1. Use Streamlit sidebar to enter:
   - Product Name
   - Category (selectbox with 3–5 options)
   - Price
2. When user clicks "Add Product", show:
   - A success message
   - The product details in a clean format

**Use components:**
- `st.sidebar.text_input`
- `st.sidebar.selectbox`
- `st.sidebar.number_input`
- `st.sidebar.button`

---

## Task 4: Mini Dashboard (`app_dashboard.py`) — ✅ Done
Create a small dashboard with:
1. Title + Description: "Simple Sales Dashboard"
2. A selectbox with months:
   ```python
   months = ["January", "February", "March", "April"]
   ```
3. A static dictionary of monthly sales:
   ```python
   sales = {
       "January": 1200,
       "February": 1500,
       "March": 900,
       "April": 2000
   }
   ```
4. Display selected month's sales using: `st.metric()` OR `st.write()`
5. Display a bar chart using: `st.bar_chart(list(sales.values()))`
   (No pandas required — simple list is allowed.)

---

## How to Run
```powershell
cd D:\Personal\Gen-AI\Tasks\Assignment8_Streamlit
.\venv\Scripts\Activate.ps1
python -m streamlit run app_basic.py      # Task 1
python -m streamlit run app_discount.py   # Task 2
python -m streamlit run app_product_form.py   # Task 3
python -m streamlit run app_dashboard.py      # Task 4
```
The app opens in the browser at http://localhost:8501.

> Note: use `python -m streamlit` instead of plain `streamlit`. Windows Application Control
> (Smart App Control) blocks the unsigned `streamlit.exe` launcher in `venv\Scripts`.
>
> Note: `pandas` is pinned to `<3` in `requirements.txt` because Smart App Control also
> blocks a DLL inside pandas 3.x, which breaks `st.table()`. pandas 2.3.x works fine.
