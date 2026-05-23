import streamlit as st

st.set_page_config(page_title="Calculator", layout="centered")

st.title("Simple Calculator")
st.write("Enter two numbers, choose an operation, and hit **Calculate**.")

col1, col2 = st.columns(2)

with col1:
    num1 = st.number_input("Enter first number", min_value=1, max_value=100, value=100)
    with col2:
        num2 = st.number_input("Enter second number", min_value=1, max_value=100, value=100)

        operation = st.number_input("Choose operation", ["Add +", "Subtrack - ", "Multiply *", "Divide /"])

        if operation == "Add +":
            result = num1 + num2
            st.success(f"The sum is: {result}")

        elif operation == "Subtrack - ":
            result = num1 - num2
            st.success(f"The subtract is: {result}")

        elif operation == "Multiply *":
            result = num1 * num2
            st.success(f"The multiplication is: {result}")

        elif operation == "Divide /":
            if num2 == 0:
                st.error("You cannot divide by zero")
            else:
                result = num1 / num2
                st.success(f"The division is: {result}")
