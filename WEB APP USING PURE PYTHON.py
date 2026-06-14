import streamlit as st
st.title(" WELCOME TO MY AI APP")
st.header ("AI,ML,AUTOMATION DEMO")
if st.button("CLICK ME!"):
    st.success("YOU CLICK THE BUTTON")
name = st.text_input("ENTER  YOUR NAME: ")
if name:
    st.write(f"HELLO {name}!")
age = st.slider("SELECT YOUR AGE",0,100)
st.write("YOUR AGE IS",age)