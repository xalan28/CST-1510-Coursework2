
import streamlit as st
st.title("Alans Web")
st.header("Welcome")
st.write("This app monitors real repository data.")
st.write("This app is created by alan")


value = st.slider("slider",10 , 65 , 25 ,20)
st.write("Slider value:", value)

if "count" not in st.session_state:
    st.session_state.count >0
if st.button("remove one"):
    st.session_state.count -= 1