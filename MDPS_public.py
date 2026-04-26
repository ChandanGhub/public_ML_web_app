# -*- coding: utf-8 -*-
"""
Created on Sun Apr 26 16:30:38 2026

@author: chandan
"""

# multiple disease predictions

import pickle
import streamlit as st
from streamlit_option_menu import option_menu

diabetes_model = pickle.load(open('trained_diabetes.sav', 'rb'))
heart_model = pickle.load(open('trained_heart_model.sav', 'rb'))

# sidebar for navigation

with st.sidebar:
    selected = option_menu('Multiple diseases prediction system',
    ['Diabetes prediction', 'Heart disease prediction'],
    icons = ['activity', 'hearts'],
    default_index = 0)
    
# 1. Creating Diabetes prediction pages

if (selected == 'Diabetes prediction'):
    
    # creating page title
    st.title('Diabetes prediction using ML')
    
    # getting thge input data from the user
    # Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age

    col1, col2, col3 = st.columns(3)
    
    with col1:
        Pregnancies = st.number_input('Number of pregnancies', min_value=0, step=1)
    with col2:
        Glucose = st.number_input('Glucose level', min_value=0, step=1)
    with col3:
        BloodPressure = st.number_input('Blood Pressure value', min_value=0, step=1)
    with col1:
        SkinThickness = st.number_input('Skin Thickness value', min_value=0, step=1)
    with col2:
        Insulin = st.number_input('Insulin level', min_value=0, step=1)
    with col3:
        BMI = st.number_input('BMI value', min_value=0.0)
    with col1:
        DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function', min_value=0.0)
    with col2:
        Age = st.number_input('Age in no.', min_value=0, step=1)
 
    # code for prediction
    Diabetes_pred = ''

    # creating a botton for prediction Result
    if st.button('Diabetes Prediction Result'):
        Diabetes_pred = diabetes_model.predict([[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]])
        if (Diabetes_pred[0] == 1):
            Diabetes_pred = 'The person is DIABETIC'
        else:
            Diabetes_pred = 'The person is NOT DIABETIC'
            
    # displaying the results 
        st.success(Diabetes_pred)# help successfully return prediction values


# 2. Heart Disease prediction pages   
if (selected == 'Heart disease prediction'):
    # page title
    st.title('Heart disease prediction using ML')
    
    # age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal
    
    
 # getting input from user using columns 
    col1, col2, col3 , col4 = st.columns(4)# no. is related to the size where the user will put value
    
    with col1:
        age = st.number_input('age', min_value=10, step=1)
    with col2:
        sex = st.number_input('sex', min_value=0, step=1)
    with col3:
        cp = st.number_input('cp', min_value=0, step=1)
    with col4:
        trestbps = st.number_input('trestbps', min_value=0)
    with col1:
        chol = st.number_input('chol', min_value=0)
    with col2:
        fbs = st.number_input('fbs', min_value=0, step=1)
    with col3:
        restecg = st.number_input('restecg', min_value=0, step=1)
    with col4:
        thalach = st.number_input('thalach', min_value=0)
    with col1:
        exang = st.number_input('exang', min_value=0, step=1)
    with col2:
        oldpeak = st.number_input('oldpeak', min_value=0.0)
    with col3:
        slope = st.number_input('slope', min_value=0, step=1)
    with col4:
        ca = st.number_input('ca', min_value=0, step=1)
    with col1:
       thal = st.number_input('thal', min_value=0, step=1)
    
    # code for prediction
    Heart_pred = ''
    
    # Button for Heart prediction result 
    if st.button('Heart Disease Prediction Result'):
        Heart_pred = heart_model.predict([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]])
        if (Heart_pred[0] == 1):
            Heart_pred = 'HEART DISEASE FOUND'
        else:
            Heart_pred = 'NORMAL HEART'
            
    # displaying the result
        st.success(Heart_pred)
