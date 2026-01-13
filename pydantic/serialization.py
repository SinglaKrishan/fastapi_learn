from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'hisar', 'state': 'haryana', 'pin': '125047'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Krishan', 'gender': 'male', 'age': 21, 'address': address1}

patient1 = Patient(**patient_dict)


temp = patient1.model_dump(exclude_unset=True)

print(temp)
print(type(temp))

temp2= patient1.model_dump_json(exclude_unset=True)
print(temp2)
print(type(temp2))