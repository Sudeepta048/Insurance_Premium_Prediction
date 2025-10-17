from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel , computed_field, Field
from typing import Literal, Annotated
import pickle
import pandas as pd
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import OneHotEncoder
# from sklearn.pipeline import Pipeline
# from sklearn.compose import ColumnTransformer
# from sklearn.metrics import accuracy_score, classification_report

# Import ML model
with open('model_1.pkl','rb') as f:
    model = pickle.load(f)

app = FastAPI()
tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2_cities = [
    "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
    "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
    "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
    "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
    "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
    "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"
]
# Pydantic model to validate incoming data
class UserInpot(BaseModel):
    age: Annotated[int,Field(...,ge=0,le=180, description="Age must be between 0 and 120",example=78)] 
    weight: Annotated[float, Field(..., ge=0, description="Weight must be between 0 and 300 kgs",example=78.4,)] 
    height: Annotated[float,Field(...,ge=0, description="Height must be between 0 and 3 meters",example=164.6)] 
    income_lpa: Annotated[float,Field(...,ge=0, description="Income must be between 0 and 1000 lpa",example=10.65)] 
    smoke: Annotated[bool, Field(..., description="True if the user is a smoker, False otherwise")]
    occupation: Annotated[Literal['retired', 'engineer', 'manager', 'teacher', 'business owner',
       'student', 'doctor', 'accountant', 'lawyer', 'consultant'], Field(..., description="Occupation of the user",example="engineer")] 
    city: Annotated[str,Field(..., description="City of the user ",example="Mumbai")] 

    @computed_field
    @property                   
    # Feature 1 : BMI
    def bmi(self) -> float:
        height_in_meters = self.height / 100  # Convert height from cm to meters
        bmi = self.weight / (height_in_meters**2)
        return round(bmi, 2)
    
    @computed_field
    @property
    # Feature 2 : Income per age
    def age_group(self) -> str:
         if self.age <25:
             return "young"
         elif self.age < 45:
            return "adult"
         elif self.age <60:
             return "middle_aged"
         else:
              return "senior"   
         
    @computed_field
    @property
    # Feature 3 : Lifestyle Risk
    def lifestyle_risk(self) -> str:
         if self.smoke and self.bmi >30:
             print("---Hight---")
             return "high"
             
         elif self.smoke and self.bmi >27:
             print("---medium---")
             return "medium"
             
         else:
            print("---low---")
            return "low"
         
    @computed_field
    @property
    # Feature 4 : City Tier
    def city_tier(self) -> str:
         if self.city in tier_1_cities:
             return "tier_1"
         elif self.city in tier_2_cities:
             return "tier_2"
         else:
             return "tier_3"

@app.get("/")
def hello():
    return {"message": "Patients Management System APi"}
         
@app.post("/predict")
def predict_premium(user_input: UserInpot):
    # Convert Pydantic model to DataFrame
    input_df = pd.DataFrame([{
        'bmi':user_input.bmi,
        'age_group':user_input.age_group,
        'city_tier':user_input.city_tier,
        'income_lpa':user_input.income_lpa,
        'occupation' : user_input.occupation,
        'lifestyle_risk':user_input.lifestyle_risk
    }])
    print('bmi',user_input.bmi)
    print('age_group',user_input.age_group)
    print('city_tier',user_input.city_tier)
    print('income_lpa',user_input.income_lpa)
    print('occupation',user_input.occupation)
    print('lifestyle_risk',user_input.lifestyle_risk)
   
    # Make prediction
    prediction = model.predict(input_df)[0]
    
    return JSONResponse(status_code=200, content={"Predicted_Catagory ":prediction})