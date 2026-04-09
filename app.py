import streamlit as st
import numpy as np
import pickle

model=pickle.load(open('/Users/smk2409/Downloads/heart/heart_disease_model.pkl','rb'))

st.title('Heart Disease Prediction Web App')
st.write(("Enter the Following details to predict the presence of heart disease:"))

age=st.number_input('Age')
sex=st.selectbox('Sex', [0, 1])
cp=st.selectbox('Chest Pain Type', [0, 1, 2, 3])
trestbp=st.number_input('Resting Blood Pressure')
chol=st.number_input('Serum Cholesterol')
fbs=st.selectbox('Fasting Blood Sugar', [0, 1])
restecg=st.selectbox('Resting Electrocardiographic Results', [0, 1, 2])
thalach=st.number_input('Maximum Heart Rate Achieved')
exang=st.selectbox('Exercise Induced Angina', [0, 1])
oldpeak=st.number_input('ST Depression Induced by Exercise')
slope=st.selectbox('Slope of the Peak Exercise ST Segment', [0, 1, 2])
ca=st.number_input('Number of Major Vessels Colored by Fluoroscopy')
thal=st.selectbox('Thalassemia', [0, 1, 2])

if st.button("PREDICT"):

    input_data=np.array([[age,sex,cp,trestbp,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]])
    prediction=model.predict(input_data)
    if prediction[0]==0:
        st.success("The person does not have heart disease.") 
    else:
        st.error("The person has heart disease.")
        

