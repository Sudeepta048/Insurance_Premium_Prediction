from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

"""         Path() Function
 The path() function is used to declare additional metadata and validation rules for path parameters.
 using path() you can add Title, Description, Ge, Le, Min_length, Max_length, Regex etc.
"""

""" Query Parameters
 Query parameters are optional key-value pairs that are appended to the end of a URL. They are used to filter, sort, or paginate data in an API request.
 Query parameters are specified after the path in the URL, following a question mark (?). Multiple query parameters are separated by ampersands (&).
 Example: /items/?skip=0&limit=10
 it allow you to set defult value, validation and add metadata like title, description etc.
"""
app = FastAPI()


#  Function to load data from a JSON file
def load_data():
    with open("patients.json", "r") as f:
        data = json.load(f)
    return data


# Save updated data back to file
def save_data(data):
    with open("patients.json", "w") as f:
        json.dump(data, f)


@app.get("/")
def hello():
    return {"message": "Patients Management System APi"}


@app.get("/about")
def about():
    return {"message": "Patients Management records"}


@app.get("/view")
def view():
    data = load_data()
    return data


# @app.get('/patient/{patient_id}')
# def get_patient(patient_id:str=Path(..., title="Patient ID", description="The ID of the patient you want to view",example = 'P001', min_length=3, max_length=10, regex="^[A-Za-z0-9_-]*$")):
#     data =  load_data()
#     if patient_id in data:
#         return data[patient_id]
#     return {'message': 'Patient not found'}


#   Implementing Path Function in the below endpoint
@app.get("/patient/{patient_id}")
def get_patient(
    patient_id: str = Path(
        ...,
        title="Patient ID",
        description="The ID of the patient you want to view",
        example="P001",
        min_length=3,
        max_length=10,
        pattern="^[A-Za-z0-9_-]*$",
    )
):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Petient not found")


#  Implementing Query Parameters in the below endpoint to filter patients by
@app.get("/Sort")
def sort_patients(
    sort_by: str = Query(
        ...,
        title="Sort By",
        description="The field to sort patients by",
        example="age",
        regex="^(age|height|weight|bmi)$",
    ),
    order: str = Query(
        "asc",
        title="Order",
        description="The order to sort patients in",
        example="asc",
        regex="^(asc|desc)$",
    ),
):
    valid_fildes = ["age","height", "weight", "bmi"]
    if sort_by not in valid_fildes:
        raise HTTPException(
            status_code=400,
            detail="Invalid sort_by value. Must be one of {valid_fildes}",
        )
    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400, detail="Invalid order value. Must be 'asc' or 'desc'"
        )
    data = load_data()
    sort_order = True if order == "desc" else False
    sorted_data = dict(
        sorted(data.items(), key=lambda item: item[1][sort_by], reverse=(sort_order))
    )
    return sorted_data


#    --------------------------------------------------------------------------
#  Creating a HTTP Post method using FastAPi and Pydantic
# ---------------------------------------------------------------------------
# Creating Pydantic class


class Patient(BaseModel):
    id: Annotated[
        str,
        Field(
            ...,
            title="Patient ID",
            description="ID of the patient",
            example="P001",
            min_length=3,
            max_length=10,
            pattern="^[A-Za-z0-9_-]*$",
        ),
    ]
    name: Annotated[
        str,
        Field(
            ...,
            description="Name of the patient",
            min_length=3,
            max_length=50,
            example="John Doe",
        ),
    ]
    city: Annotated[
        str,
        Field(
            ...,
            description="City of the patient",
            min_length=3,
            max_length=50,
            example="New York",
        ),
    ]
    age: Annotated[
        int, Field(..., description="Age of the patient", ge=0, le=120, example=30)
    ]
    weight: Annotated[
        float,
        Field(
            ..., description="Weight of the patient in kg", ge=0, le=500, example=70.5
        ),
    ]
    gender: Annotated[
        Literal["Male", "Female", "Others"],
        Field(..., description="Gender of the patient"),
    ]
    height: Annotated[
        float,
        Field(
            ..., description="height of the patient in kg", ge=0, le=500, example=70.5
        ),
    ]  # in centimeters

    # computed field to calculate BMI (Body Mass Index)
    @computed_field
    @property
    def bmi(self) -> float:
        height_in_meters = self.height / 100  # Convert height from cm to meters
        bmi = self.weight / (height_in_meters**2)
        return round(bmi, 2)

    # computed field to provide health verdict based on BMI
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"


# Creating POST method to add new patient
@app.post("/create")
def create_patient(patient: Patient):
    # Load existing data
    data = load_data()
    # Check if patient ID already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient ID already exists")
    # Add new patient to data
    # patient is a pydantic type object, we need to convert it to dictionary using model_dump() method
    #  exclude parameter is used to exclude the 'id' field from the dictionary as it's already used as the key in the data dictionary
    data[patient.id] = patient.model_dump(
        exclude=["id"]
    )  # Exclude 'id' field as it's already used as the key

    #    Save updated data back to file
    save_data(data)

    return JSONResponse(
        status_code=201,
        content={
            "message": "Patient created successfully",
            "patient": data[patient.id],
        },
    )


##    --------------------------------------------------------------------------
#  Update patient details through HTTP PUT method using FastAPi and Pydantic
# ---------------------------------------------------------------------------
# Creating Pydantic class


class PatientUpdate(BaseModel):

    name: Annotated[
        Optional[str],
        Field(
            default=None,
            description="Name of the patient",
            min_length=3,
            max_length=50,
            example="John Doe",
        ),
    ]
    city: Annotated[
        Optional[str],
        Field(
            None,
            description="City of the patient",
            min_length=3,
            max_length=50,
            example="New York",
        ),
    ]
    age: Annotated[
        Optional[int],
        Field(default=None, description="Age of the patient", ge=0, le=120, example=30),
    ]
    weight: Annotated[
        Optional[float],
        Field(
            default=None,
            description="Weight of the patient in kg",
            ge=0,
            le=500,
            example=70.5,
        ),
    ]
    gender: Annotated[
        Optional[Literal["Male", "Female"]],
        Field(default=None, description="Gender of the patient"),
    ]
    height: Annotated[
        Optional[float],
        Field(
            default=None,
            description="height of the patient in kg",
            ge=0,
            le=500,
            example=70.5,
        ),
    ]  # in centimeters


@app.put("/update/{patient_id}")
def update_patient(patient_id: str, patient_update: PatientUpdate):
    # Load existing data
    data = load_data()

    # Check if patient ID exists
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    existing_patient_info = data[patient_id]

    # Update patient details
    # Exclude 'id' field and only include fields that are set (not None) using exclude_unset=True
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    print("Updated Patient Info:", updated_patient_info)
    # Update only the fields that are provided in the request
    for key, value in updated_patient_info.items():
        if value is not None:
            existing_patient_info[key] = value
    # update the patient info in the main data dictionary
    data[patient_id] = existing_patient_info

    # But there is a issue the values of computed fields (bmi and verdict) are not updated
    # To solve this issue we can create a temporary Patient object with the updated data and then get the computed fields from it

    # If  weight or height are updated, we can directly create the Patient object
    if "weight" in updated_patient_info or "height" in updated_patient_info:
        existing_patient_info["id"] = (
            patient_id  # Add 'id' back to the dictionary for creating Patient object
        )
        patient_pydantic_object = Patient(**existing_patient_info)
        existing_patient_info = patient_pydantic_object.model_dump(
            exclude="id"
        )  # This will include the updated computed fields
        data[patient_id] = (
            existing_patient_info  # Update the main data dictionary with the updated info
        )

    # Save updated data back to file
    save_data(data)
    return JSONResponse(
        status_code=200,
        content={
            "message": "Patient updated successfully",
            "patient": data[patient_id],
        },
    )


# --------------------------------------------------------------------------
#  Delete patient details through HTTP DELETE method using FastAPi and Pydantic
# ---------------------------------------------------------------------------
@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    # Load existing data
    data = load_data()

    # Check if patient ID exists
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")

    # Delete patient from data
    deleted_patient = data.pop(
        patient_id
    )  # pop() method removes the specified key and returns the corresponding value
    #   Or
    # del data[patient_id]  # del keyword removes the specified key-value pair from the dictionary

    # Save updated data back to file
    save_data(data)
    return JSONResponse(
        status_code=200,
        content={"message": "Patient deleted successfully", "patient": deleted_patient},
    )
