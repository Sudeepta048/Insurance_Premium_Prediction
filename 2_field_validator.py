from pydantic import BaseModel, Field, AnyUrl, EmailStr, field_validator
from typing import Optional, Annotated, List, Dict
# field_validator is used to validate individual value (only for single value)
# Step 1: Define the Pydantic model 

class Patient(BaseModel):
    name:str
    email:str
    age:int
    weight:float
    married:Optional[bool] = None
    alergies:List[str]
    contact_details:Dict[str,int]

    @field_validator('email') # class method to validate email domain
    @classmethod
    def email_validator(cls,emailvalue):
        valid_domains =['hdfc.com','icic.com','axic.com']
        domain = emailvalue.split('@')[-1]
        if domain not in valid_domains:  
            raise ValueError('Email domain must be one of the following: [hdfc.com,icic.com,axic.com]')
    
    # class method to validate age    
    @field_validator('age',mode='after')  # mode = 'after' means the validation will be done after type conversion
    @classmethod    
    def age_validator(cls,agevalue):
        if 0<agevalue<120:
            return agevalue 
        raise ValueError('Age must be between 0 and 120')
        

# Step 2: Create an instance of the model
patient_data = {'name':'John Doe',
                'email':'suf@axic.com',
                'age':"30",'weight':70.5,
                'married':True,'alergies':['pollen','dust'],
                'contact_details':{'home':1234567890,'work':9876543210}}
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