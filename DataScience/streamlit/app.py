import streamlit as st
import pandas as pd
import numpy as np

name = st.text_input("Enter your name")
str = f"Hello {name}"
st.write(str)

st.title("Welcome to streamlit ")
data = {
    "name" : ["karthik","Sunny","bunny"],
    "age" : [19,20,21]
}
sample = pd.DataFrame(data)
st.write(sample)

st.slider("Enter a range",0,25,100)
st.file_uploader("Enter any file")
dt = pd.DataFrame(
    np.random.randn(20,3),columns=['A','B','C']
 )
st.line_chart(dt)

