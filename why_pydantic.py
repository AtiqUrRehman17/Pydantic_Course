# step 1 to define pydantic model for the schema
from pydantic import BaseModel

class Patient(BaseModel):
    name:str
    age:int
    # so step 1 complete to define the schema


def insert_patient_data(patient:Patient):
    
    print(patient.name)
    print(patient.age)
    print('inserted data')

# so step 2 make a object of the class
patient_info = {'name':'atiq','age':30} 
patient1= Patient(**patient_info)

# step 3 to send the pydantic object to the function above
insert_patient_data(patient1)