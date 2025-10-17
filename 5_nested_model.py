from pydantic import BaseModel, Field
from typing import List, Dict, Optional


class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str


class Patient(BaseModel):
    name:str
    age:int
    gender:str
    address:Address  # Nested model


address_dict={
    "street": "123 Main St",
    "city": "Springfield",
    "state": "IL",
    "zip_code": "62701"
}

address1 = Address(**address_dict)  # Creating an instance of the nested model

patient_data = {
    'name': 'John Doe',
    'age': 30,
    'gender':'Male',
    'address': address1}  # Using the nested model instance

patient1= Patient(**patient_data)  # Creating an instance of the main model
print(patient1)
print(patient1.address.city)  # Accessing nested model fields
# def insert_patient_data(patient:Patient):
#     print('Name:',patient.name)
#     print('Age:',patient.age)
#     print('address:',patient.address)

# insert_patient_data(patient1)