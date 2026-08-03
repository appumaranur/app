import streamlit as st
st.title("⭐⭐My first streamlit app 💫⭐ ")
name=st.text_input("enter your name")
if st.button("Button"):
   st.write(f"Hello,{name}")
