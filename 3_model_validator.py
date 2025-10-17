from pydantic import BaseModel, EmailStr, model_validator
from typing import Optional, Annotated, List, Dict

class Patient(BaseModel):
    name:str
    email:str
    age:int
    weight:float
    married:Optional[bool] = None
    alergies:List[str]
    contact_details:Dict[str,int]

    @model_validator(mode='after') # class method to validate entire model (for multiple values)
    def validate_emergency_contact(cls,model):
        if model.age >60 and 'emergency' not in model.contact_details:
            raise ValueError('Emergency contact is required for patients above 60 years old')
        return model


# Step 2: Create an instance of the model
patient_data = {'name':'John Doe',
                'email':'suf@axic.com',
                'age':"89",'weight':70.5,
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
    print("Data inserted successfully") 

insert_patient_data(patient)
