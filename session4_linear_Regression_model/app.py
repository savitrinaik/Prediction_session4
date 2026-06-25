import streamlit as st
import joblib
model=joblib.load('session4_Linear_Regression_Model.pkl')
st.title('student marks prediction')
st.write('predict marks based on study hours')
study_hours = st.number_input( 
    "Enter study hours",
      min_value=0.0,
      max_value=100.0,
      value=1.0, 
      step=0.5
)
if st.button('Predict'):
    prediction = model.predict([[study_hours]])
    st.success(f"Predicted marks: {prediction[0]:.2f}")
