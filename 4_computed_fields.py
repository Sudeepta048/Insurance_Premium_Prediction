from pydantic import BaseModel, EmailStr,computed_field
from typing import List, Dict, Optional
# Computed fields are read-only fields that are not stored in the database but are derived from other fields in the model.
# They are defined using the @computed_field decorator and are typically used to provide additional information about the model that is not directly stored in the database.
# Computing field is generated from other fields dynamiclly

class Patient(BaseModel):
    name:str
    email:str
    age:int
    weight:float
    height:float # in centimeters
    married:Optional[bool] = None
    alergies:List[str]
    contact_details:Dict[str,int]

    @computed_field  # computed field to calculate BMI (Body Mass Index)
    @property   
    def bmi(self) -> float:
        height_in_meters = self.height / 100  # Convert height from cm to meters
        bmi = self.weight / (height_in_meters ** 2)
        return round(bmi, 2)
    
# Step 2: Create an instance of the model
patient_data = {'name':'John Doe',
                'email':'suf@axic.com',
                'age':"89",'weight':70.5,
                'height':165,
                'married':True,'alergies':['pollen','dust'],
                'contact_details':{'emergency':'9876543210','home':1234567890,'work':9876543210}}
patient = Patient(**patient_data)   

def insert_patient_data(patient:Patient):
    print('Name:',patient.name)
    print('Email:',patient.email)
    print('Age:',patient.age)
    print('Weight:',patient.weight)
    print('Married:',patient.married)
    print('Allergies:',patient.alergies)
    print('Contact Details:',patient.contact_details)
    print('BMI:',patient.bmi)
    print("Data inserted successfully") 

insert_patient_data(patient)
