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
    "name": "John Doe",
    "age": 30,
    'gender':'Male',
    'address': address1}  # Using the nested model instance

patient1= Patient(**patient_data)  # Creating an instance of the main model

temp = patient1.model_dump_json()  # Serialize to JSON
print(temp)
print(type(temp))



temp1=patient1.model_dump(include=['name','gender'])  # We can coutomized the output
print(temp1)
print(type(temp1)) 

temp1=patient1.model_dump(exclude=['age'])  # We can coutomized the output
print(temp1)
print(type(temp1)) 

#  excliude unset is used to exclude the fields which are not set (None)
temp2=patient1.model_dump(exclude_unset=True)  # We can coutomized the output
print(temp2)