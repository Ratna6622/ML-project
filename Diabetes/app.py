import streamlit as st
import joblib
st.title("Diabetes Prediction🤒")
st.write("My First ML Project using Streamlit")
model=joblib.load('model_trained.pkl')


Pregnancies=st.number_input("Enter pregnancies", min_value=0)
Glucose=st.number_input("Enter Glucose", min_value=0)
BloodPressure=st.number_input("Enter BP", min_value=0)
SkinThickness=st.number_input("Enter SKTH", min_value=0)
Insulin=st.number_input("Enter Insuline", min_value=0.0)
BMI=st.number_input("Enter Bmi", min_value=0.0)
DiabetesPedigreeFunction=st.number_input("Enter Diabetespedigree", min_value=0.0)
Age=st.number_input("Enter Age", min_value=0)
if st.button("Prediction"):
    input_list=[[Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age]]
    final_prediction=model.predict(input_list)
    if final_prediction[0]==1:
        st.error("Person having Diabetes")
    else:
        st.success("Person don't have Diabetes")