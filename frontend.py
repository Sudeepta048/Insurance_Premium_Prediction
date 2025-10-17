import streamlit as st
import requests 

API_URL= "http://127.0.0.1:8000/predict"

st.title("Insurance Premium Catagory Predictor")
st.markdown("Enter your details below")

# Input Fields
age=st.number_input("age",min_value=1, max_value=150, value=30)
weight =st.number_input("Weight", min_value=1.0, value=65.0)
height=st.number_input("Height",min_value=1.0,value=1.7)
income_lpa=st.number_input("Annual Income",min_value=0.1,value=10.0)
smoke=st.selectbox("Are you a smoker", options=[True,False])
city = st.text_input("City",value="Mumbai")
Occupation=st.selectbox("Occupation",['retired', 'engineer', 'manager', 'teacher', 'business owner',
       'student', 'doctor', 'accountant', 'lawyer', 'consultant'])

if st.button("Predict Premium Catagory"):
    input_data = {
        "age":age,
        "weight":weight,
        "height":height,
        "income_lpa":income_lpa,
        "smoke":smoke,
        "city":city,
        "occupation":Occupation
    }

    # try:
    #     response = requests.post(API_URL, json=input_data)
    #     if response.status_code==200:
    #         result = response.json()
    #         # print("Ststus code is : ",response.status_code)
    #         # for i in result:
    #         #     print(i)
    #         # print("Ststus code is : ",result.keys())
    #         st.success(f"Predicted Insurance Premium Catagory:  **{result.get('Predicted_Catagory')}**")
    #     else:
    #         st.error(f"API Error :  {response.status_code} - {response.text}")
    
    # except requests.exceptions.ConnectionError:
    #     st.error("Could not connect to the FastAPI server. Make sure it's runnin in port 8000")
    try:
        response = requests.post(API_URL, json=input_data)
        result = response.json()
        
        if response.status_code == 200 and "response" in result:
            print("--------------------")
            prediction = result["response"]
            st.success(f"Predicted Insurance Premium Category: **{prediction['predicted_category']}**")
            st.write("🔍 Confidence:", prediction["confidence"])
            st.write("📊 Class Probabilities:")
            st.json(prediction["class_probabilities"])

        else:
            st.error(f"API Error: {response.status_code}")
            st.write(result)

    except requests.exceptions.ConnectionError:
        st.error("❌ Could not connect to the FastAPI server. Make sure it's running.")

