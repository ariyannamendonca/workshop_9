import streamlit as st

with st.sidebar:
    name = st.text_input("Enter your name")
    passwd = st.text_input("Enter your password")
    if st.button("login"):
        st.write(name + "is attempting to login")
        st.switch_page("1_visual")
        st.stop()

st.title("Intelligence platform")
st.write("Please login to access the application!")
