import streamlit as st
st.title("Power calculator")
st.write("This app calculates the squre, cube and fifth power of the number.")
number = st.number_input("Enter a number", value=0)
square = number ** 2
cube = number ** 3
fifth_power = number ** 5
st.write(f"The square of {number} is {square}.")
st.write(f"The cube of {number} is {cube}.")
st.write(f"The fifth power of {number} is {fifth_power}.")
