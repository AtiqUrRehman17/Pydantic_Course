# step 1 to define pydantic model for the schema
from pydantic import BaseModel,EmailStr,AnyUrl,model_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:str 
    age:int
    email:EmailStr
    weight : float
    married : bool
    contact_details:Dict[str,str]
    
    # model validator for age if age is greater then 60 sa we sholud have an emergency contact number else we will not create the patient
    @model_validator(mode='after')
    @classmethod
    def validate_emergency_cantact(cls,model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise TypeError('patients older then 60 must have an emergency contact details')
        return model
    
    
def insert_patient_data(patient:Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print('inserted data')
    
    
    
patient_info = {'name':'atiq','email':'abc@ubl.com','age':70,'weight':63,'married':True,'contact_details':{'phone':'0000000','emergency':'23232'}}
patient1= Patient(**patient_info)

# step 3 to send the pydantic object to the function above
insert_patient_data(patient1)