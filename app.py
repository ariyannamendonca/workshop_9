import streamlit as st
def update_title():
    st.title("MDI APP" + str(st.session_state.x))

if "x" not in st.session_state:
    st.session_state.x = False

st.set_page_config(
    page_title = "MDI app",
    layout="wide",
    page_icon = "image/mdi.jpg"
)

with st.sidebar:
    st.header("login menu")
    name1 = st.text_input("Enter your username: ")
    password1 = st.text_input("Enter your password: ", type="password")

st.title("Multi domain intelligence app")
col1, col2 = st.columns(2)
with col1:
    st.write("this is my page content")
with col2:
    st.write("value pf x: " , st.session_state.x)

name = st.text_input("username: ")
password = st.text_input("password: ", type="password")

st.title("Multi-domain intelligence app")
st.write("This is my page content!")
st.write("This is my second page content!")

if st.button("Login"):
    st.session_state.x = 10
    update_title()
    st.write("The user: " + name+ " is trying to log in!")


with st.expander("About the app: "):
    st.write("All the app was done by me and not AI.")

