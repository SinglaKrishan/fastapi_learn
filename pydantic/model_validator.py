from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    url: AnyUrl
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: bool = False
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError("Emergency contact is required for patients above 60 years")
        return model
    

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
    "age": "65",
    "email": "johndoe@hdfc.com",
    "url": "https://wellfound.com/jobs",
    "weight": 70.5,
    "married": True,
    "allergies": ["Pollen", "Dust"],
    "contact_details": {
        "phone": "000000000000",
        "emergency" : "000000000000"
    }
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
update_patient_data(patient1)