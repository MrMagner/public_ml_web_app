import numpy as np
import pandas as pd
import streamlit as st
from streamlit_option_menu import option_menu
import pickle

diabetes_model = pickle.load(open("D:/DSA/ML Course/diabetes_model.sav", 'rb'))
heart_disease_model = pickle.load(open("D:/DSA/ML Course/heart_disease_model.sav", 'rb'))

with st.sidebar:
    selected = option_menu("Multiple Disease Prediction System", ["Diabetes Prediction", "Heart Disease Prediction"],icons=['activity', 'heart'], default_index=0)

if selected == 'Diabetes Prediction':

    st.title("Diabetes Prediction")

    Pregnancies = st.number_input("Number of pregnancies:")
    Glucose = st.number_input("Glucose Level:")
    BloodPressure = st.number_input("Blood Pressure value:")
    SkinThickness = st.number_input("SkinThickness value:")
    Insulin = st.number_input("Insulin Level:")
    BMI = st.number_input("BMI value:")
    DiabetesPedigreeFunction = st.number_input("Diabetes Pedigree Function value:")
    Age = st.number_input("Age of the person:")

    diagnosis = ''

    if st.button("Diagnosis"):
        diagnosis = diabetes_model.predict([[Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age]])

        if diagnosis == 1:
            diagnosis = 'The person is diabetic'
        else:
            diagnosis = "The person is not diabetic"

    st.success(diagnosis)

if selected == "Heart Disease Prediction":
    st.title("Heart Disease Prediction")

    # age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal

    age = st.number_input("Age of the person:")
    sex = st.number_input("sex:")
    cp = st.number_input("cp value:")
    trestbps = st.number_input("trestbps value:")
    chol = st.number_input("chol Level:")
    fbs = st.number_input("fbs value:")
    restecg = st.number_input("restecg value:")
    thalach = st.number_input("thalach value:")
    exang = st.number_input("exang value:")
    oldpeak = st.number_input("oldpeak value:")
    slope = st.number_input("slope value:")
    ca = st.number_input("ca value:")
    thal = st.number_input("thal value:")

    diagnosis = ''

    if st.button("Diagnosis"):
        diagnosis = heart_disease_model.predict([[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]])

        if diagnosis == 0:
            diagnosis = "The person doesn't have heart disease"
        else:
            diagnosis = "The person doeshave heart disease"
    st.success(diagnosis)





