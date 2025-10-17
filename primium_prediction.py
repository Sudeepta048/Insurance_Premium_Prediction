from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated
import pickle
import pandas as pd

# Import the ML model
try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)  # Load the model
except FileNotFoundError:
    model = None
    print("Error: 'model.pkl' file not found. ========.")
except Exception as e:
    model = None
    print(f"Error loading model==========: {e}")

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
# Pydantic model for Patient
class UserInput(BaseModel):
    age: Annotated[int, Field(title="Age of the patient", ge=0, le=120, example=30)]
    weight: Annotated[
        float, Field(title="Weight of the patient in kg", ge=0, le=500, example=70.5)
    ]
    height: Annotated[
        float, Field(title="Height of the patient in cm", ge=0, le=300, example=175.5)
    ]
    income_lpa: Annotated[
        float, Field(title="Income of the patient in LPA", ge=0, le=1000, example=5.5)
    ]
    smoker: Annotated[bool, Field(title="Is the patient a smoker?", example=False)]
    city: Annotated[
        str,
        Field(
            title="City of the patient", min_length=3, max_length=50, example="Mumbai"
        ),
    ]
    occupation: Annotated[
        Literal[
            "retired",
            "freelancer",
            "student",
            "government_job",
            "business_owner",
            "unemployed",
            "private_job",
        ],
        Field(
            title="Occupation of the patient",
            min_length=3,
            max_length=50,
            example="private_job",
        ),
    ]

    @computed_field
    @property
    def bmi(self) -> float:
        """Compute BMI from weight and height."""
        height_in_meters = self.height / 100  # Convert height from cm to meters
        bmi_value = self.weight / (height_in_meters**2)
        return round(bmi_value, 2)  # Round to 2 decimal places for better readability  
    
    @computed_field
    @property
    def lifestyle(self) -> str:
        if self.smoker and self.bmi >= 30:
            return "high"
        elif self.smoker or self.bmi >= 27:
            return "medium"
        else:
            return "low"
        
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif  self.age < 55:
            return "adult"
        elif self.age < 60:
            return "middle aged"
        else:
            return "senior"

      
    @computed_field
    @property
    def city_tire(self) -> int:
        
        if self.city.lower() in tier_1_cities:
            return "tier 1"
        elif self.city.lower() in tier_2_cities:
            return "tier 2"
        else:
            return "tier 3"
        

@app.get('/')
def home():
    return {"message": "Welcome to the Insurance Premium Prediction API"}

@app.post('/predict')
def predict_primium(data: UserInput):
    input_df = pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle': data.lifestyle,
        'city_tier': data.city_tire,
        'occupation': data.occupation,
        'income_lpa': data.income_lpa
    }])
   
    prediction = model.predict(input_df)[0]

    return JSONResponse(status_code=200,content={"predicted_premium":prediction})
    # return JSONResponse(status_code=200,content={"predicted_premium":'medium'})


