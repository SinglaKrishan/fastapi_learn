from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str, Field(pattern=r'^[a-zA-Z\s]+$', max_length=50, title = "Name of the patient", 
                               description="Goive the name of the patient in less then 50 chars", examples= ["Krishan", "Aniket"])]
    age: int = Field(gt=0, lt=120)
    email: EmailStr
    url: AnyUrl
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: bool = False
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]


def insert_patient_data(patient: Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.married) 
    print("inserted")
    
def update_patient_data(patient: Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print("Updated")
    
patient_info = {
    "name": "John Doe",
    "age": "30",
    "email": "johndoe@gmail.com",
    "url": "https://wellfound.com/jobs",
    "weight": 70.5,
    "married": True,
    "allergies": ["Pollen", "Dust"],
    "contact_details": {
        "phone": "000000000000"
    }
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
update_patient_data(patient1)