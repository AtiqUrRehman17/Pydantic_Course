from pydantic import BaseModel, EmailStr
from typing import Dict

class address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool
    house: address  # This expects the key to be 'house'

# Create address object
address_dict = {'city': 'bannu', 'state': 'kpk', 'pin': '1212'}
address1 = address(**address_dict)

# Use 'house' to match the Patient model
patient_dict = {
    'name': 'atiq',
    'age': 22,
    'email': 'abc@gmail.com',
    'weight': 22.2,
    'married': True,
    'house': address1
}

# Create patient object
patient1 = Patient(**patient_dict)

temp = patient1.model_dump(include=['age']) # include parameter to export only one fied or two fiels just add thir name in list
# if u wnat json
# temp = patient1.model_dump_json()

print(temp)
print(type(temp))

# now we have to export the pydantic models as python dict or json