import streamlit as st

# --- Calculator Logic ---

def calculate(num1, num2, operation):
    """Performs the selected arithmetic operation."""
    # Attempt to convert input strings to floats
    try:
        num1 = float(num1)
        num2 = float(num2)
    except ValueError:
        return "Error: Invalid number input."

    if operation == '+':
        return num1 + num2
    elif operation == '-':
        return num1 - num2
    elif operation == '*':
        return num1 * num2
    elif operation == '/':
        if num2 == 0:
            return "Error: Cannot divide by zero."
        return num1 / num2
    else:
        # Should not happen with the provided selectbox options
        return "Error: Invalid operation."

# --- Streamlit UI Setup ---

st.set_page_config(
    page_title="Simple Streamlit Calculator",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.title("🔢 Simple Streamlit Calculator")

st.markdown("""
This app performs basic arithmetic operations. 
Enter two numbers and select an operation to see the result.
---
""")

# Input Fields using st.columns for responsive layout
col1, col2 = st.columns(2)

with col1:
    # Use default values for easy testing
    number1 = st.text_input("First Number", value="10", key="num1_input")
with col2:
    number2 = st.text_input("Second Number", value="5", key="num2_input")

# Operation Selector
operation = st.selectbox(
    "Select Operation",
    ('+', '-', '*', '/'),
    index=0
)

# Calculate Button
if st.button("Calculate Result", key="calculate_button", type="primary"):
    # Perform calculation
    result = calculate(number1, number2, operation)

    # Display the result
    st.markdown("### Result:")
    
    if isinstance(result, str) and result.startswith("Error"):
        # Display error message for invalid input or division by zero
        st.error(f"**Calculation Failed:** {result}")
    else:
        # Display success message and trigger balloons for visual flair
        try:
            # Format result to two decimal places if it's a non-integer float
            display_result = f"{result:,.2f}" if isinstance(result, float) and result % 1 != 0 else str(result)
        except:
            display_result = str(result)
            
        st.balloons()
        st.success(f"**{number1} {operation} {number2}** = **{display_result}**")

# App footer
st.markdown("""
---
*To use this app, save the files to a GitHub repository and deploy it via Streamlit Cloud.*
""")
