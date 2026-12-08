import streamlit as st
import pandas as pd

df = pd.read_csv("bmw.csv")

st.header("BMW Dataset Overview")
st.write("Here is a preview of the BMW dataset:")
st.dataframe(df)

st.subheader("Dataset Summary Statistics")
st.write(df.describe())

dfMinYear = df['year'].min()
dfMaxYear = df['year'].max()
st.write(f"The dataset contains BMW cars from the year {dfMinYear} to {dfMaxYear}.")
st.write(f"Total number of entries in the dataset: {len(df)}")