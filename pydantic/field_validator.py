from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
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
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        
        valid_domains = ['hdfc.com', 'icici.com']
        #abc@gmail.com
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError("Invalid email domain")
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode = 'after ')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError("Age should be in between 0 and 100")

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
    "email": "johndoe@hdfc.com",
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