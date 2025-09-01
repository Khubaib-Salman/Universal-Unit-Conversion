import streamlit as st
from pint import UnitRegistry

# Initialize unit registry
ureg = UnitRegistry()
Q_ = ureg.Quantity

# Title
st.title("Universal Unit Converter - Made by Khubaib Salman")

# Sidebar info
st.sidebar.header("Instructions")
st.sidebar.write("1. Select a category.\n"
                 "2. Choose units to convert from and to.\n"
                 "3. Enter a numeric value.\n"
                 "4. Click **Convert** to see the result.\n"
                 "5. Use **Reset** to clear inputs.")

# Conversion categories and units
categories = {
    "Length": ["millimeter", "centimeter", "meter", "kilometer", "inch", "foot", "yard", "mile"],
    "Mass": ["milligram", "gram", "kilogram", "ton", "pound", "ounce"],
    "Area": ["square_centimeter", "square_meter", "square_kilometer", "acre", "hectare"],
    "Temperature": ["celsius", "fahrenheit", "kelvin"],
    "Volume": ["milliliter", "liter", "cubic_meter", "gallon"],
    "Speed": ["meter/second", "kilometer/hour", "mile/hour", "knot"],
    "Time": ["second", "minute", "hour", "day"],
    "Energy": ["joule", "calorie", "kilowatt_hour"],
    "Pressure": ["pascal", "bar", "atm", "psi"]
}

# Session state reset
if "value" not in st.session_state:
    st.session_state.value = ""
if "result" not in st.session_state:
    st.session_state.result = None

# Select category
category = st.selectbox("Select Conversion Category", list(categories.keys()))

# Select units
from_unit = st.selectbox("From Unit", categories[category])
to_unit = st.selectbox("To Unit", categories[category])

# Input value
value = st.text_input("Enter Value", st.session_state.value)

col1, col2 = st.columns(2)

# Convert button
if col1.button("Convert"):
    try:
        if value.strip() == "":
            st.warning("Please enter a value to convert.")
        else:
            quantity = Q_(float(value), from_unit)
            converted = quantity.to(to_unit)
            st.session_state.result = f"{value} {from_unit} = {converted.magnitude:.4f} {to_unit}"
            st.success(st.session_state.result)
    except Exception as e:
        st.error(f"Conversion error: {e}")

# Reset button
if col2.button("Reset"):
    st.session_state.value = ""
    st.session_state.result = None
    st.rerun()

# Display result
if st.session_state.result:
    st.info(st.session_state.result)

# Footer info
st.markdown("---")
st.markdown("**This tool helps you easily convert between different units of measurement.**")
