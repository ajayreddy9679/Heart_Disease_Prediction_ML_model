import pandas as pd
import streamlit as st
import joblib


model=joblib.load("model.pkl")


st.title("Heart Disease Prediction App")
st.subheader("A machine learning model for Prediction")
st.write("Hey this is Ajay")

# taking all inputs from users
# Age  Sex	ChestPainType	RestingBP	Cholesterol	FastingBS	RestingECG	MaxHR	ExerciseAngina	Oldpeak	ST_Slope

age=st.number_input(label="Enter age",min_value=20,max_value=100)
gender=st.selectbox(label="Gender",options=[0,1])
cpt=st.selectbox(label="Chest Pain Type",options=[0,1,2,3])
rb=st.number_input(label="RestingBP",min_value=50,max_value=200)
ch=st.number_input(label="Cholesterol",min_value=50,max_value=100)
re=st.number_input(label="Fasting Blood Sugar",min_value=0,max_value=1)
fbs=st.selectbox(label="FastingBS",options=[0,1])
mhr=st.number_input(label="MaxHR",min_value=20,max_value=200)
ea=st.selectbox(label="ExerciseAngina",options=[0,1])
op=st.number_input(label="Oldpeak",min_value=0.0,max_value=10.0)
st_slope=st.selectbox(label="ST_Slope",options=[0,1,2])


if st.button(label="Predict"):
    response=model.predict([[age,gender,cpt,rb,ch,re,fbs,mhr,ea,op,st_slope]])
    if response[0]==1:
        st.error("You have heart disease")
    else:
        st.success("You do not have heart disease")
