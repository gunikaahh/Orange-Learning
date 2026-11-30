
import streamlit as st

st.title("My First Streamlit App")

name = st.text_input("Enter your name:")

st.write("Hello! I am creating my first web application.")

if name:
    st.success(f"Welcome, {name}!")
