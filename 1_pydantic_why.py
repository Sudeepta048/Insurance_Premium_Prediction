from pydantic import BaseModel,EmailStr,Field, AnyUrl # importing BaseModel and EmailStr from pydantic
from typing import List, Dict,Optional, Annotated # importing List and Dict for type hinting for using (List [str], Dict[str, int])


#  Pydantic is a data validation and settings management library for Python, based on Python type annotations.
#  It is used to define data models with type hints, and it automatically validates and serializes data based on those models.
#  Pydantic is used in FastAPI to define request and response models, ensuring that the data being sent and received by the API is valid and conforms to the expected schema.

# Python hunting type hints the data tipe of a variable is known at compile time.
#  But in Python, the data type of a variable is determined at runtime, which can lead to errors if the wrong type of data is passed to a function or method.
#  Pydantic helps to catch these errors early by validating the data against the defined schema at runtime.

"""
Problems 
1. Type validation (EX- age should be integer)
2. value validation(EX- age can't be negative)
"""
def insert_patients_data(name,age):
    # Type validation will work but not fisseble for large application(We can do the same for all variables, it will increase unnecessary boiler code)
    if type(name)  == str and type(age) == int:
          print('Name is ',name)
          print("Age is ",age)
          print("Data inserted successfully")
          
    else:
         raise TypeError("Invalid data type. Name must be a string and age must be an integer.")
    
insert_patients_data("John Doe",30)
# insert_patients_data("John Doe", 'thrity')

# Pydantic Implementation stp by step
# Step 1: Using Pydantic to solve the above problems
class Patient(BaseModel):
    name: str = Field(..., title="Name of the patient", min_length=3, max_length=50, example="John Doe")
    age: int = Field(..., title="Age of the patient", ge=0, le=120, example=30)  # ge = greater than or equal to, le = less than or equal to

# Step 2: 
patients_info = {"name": "Sudeepta Kumar Pradhan", "age": 25}
patient1 = Patient(**patients_info)  # Unpacking the dictionary to match the model fields
# Step 3: Accessing the fields
def insert_patients_data_withpydantic(patient: Patient):
      print('Name is ',patient.name)
      print("Age is ",patient.age)
      print("Data inserted successfully")

def update_patients_data_withpydantic(patient: Patient):
      print('Name is ',patient.name)
      print("Age is ",patient.age)
      print("Updated successfully")

insert_patients_data_withpydantic(patient1)
update_patients_data_withpydantic(patient1)



# Pydantic for Different data types
class pydantic_for_Different_data_types(BaseModel):
    # Annotations are used to provide additional information about a variable or function parameter.
    # Here, we are using Annotated to add metadata to the company_name field.
    company_name:Annotated[Optional[str], Field(title="Company Name", min_length=3, max_length=50, example="ABC Corp")] = "ABC Corp"  # Required field with a default value

    email: Optional[EmailStr] =None # Email field Optional(None defult value is required)

    # email: EmailStr # Email field Required 
    
    linkdine_url :Optional[AnyUrl]=None  # URL field
    # integer field
    phonenumber:int = 9777611751 # Required field (Passingdefylt value)
    name: Optional[str] = Field(None, title="Name of the patient", min_length=3, max_length=50, example="John Doe")  # Optional field with a default value of None
    # boolean field
    married: Optional[bool] = Field(defult = None, title="Marital status", example=True)  # Optional field with a default value of None
    # List of strings (Required field)
    symptoms: List[str] = Field(..., title="List of symptoms", min_items=1, max_items=10, example=["fever", "cough", "headache"])
    # Dictionary with string keys and integer values (Required field)
    # Using strict=True to ensure that the values are of the correct type(No type conversion will be done)
    vitals: Dict[str, int] = Field( title="Dictionary of vitals", example={"heart_rate": 80, "blood_pressure": 120},strict=True)  # strict=True ensures that the values are of the correct type

data1 = {
    "symptoms": ["fever", "cough", "headache"],"vitals":{"heart_rate": 80, "blood_pressure": 120},"married": True}
patient2 = pydantic_for_Different_data_types(**data1)

def insert_patients_data_withpydantic_various_datatypes(patient: pydantic_for_Different_data_types):
      print('Symptoms are ',patient.symptoms)
      print("Vitals are ",patient.vitals)
      print("Marital status is ",patient.married)  
      print("Name is ",patient.name) 
      print("Phone number is ",patient.phonenumber)
      print("Email is ",patient.email)
      print("Linkdine URL is ",patient.linkdine_url)   
      print("Company name is ",patient.company_name) 
      print("Data inserted successfully")

insert_patients_data_withpydantic_various_datatypes(patient2)