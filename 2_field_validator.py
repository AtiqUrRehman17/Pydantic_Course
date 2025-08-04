# step 1 to define pydantic model for the schema
from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:str 
    age:int
    email:EmailStr
    weight : float
    married : bool
    cantect_details:str
    
    @field_validator('email')
    @classmethod
    def cls_validator(cls,value):
        
        valid_domains = ['hbl.com','ubl.com']
        domain_name = value.split('@')[-1]
        
        if domain_name not in valid_domains:
            raise TypeError('Not a valid domain')
        
        return value
    
    # transformation on name
    @field_validator('name')
    @classmethod
    def transform_name(cls,value):
        return value.upper()
    
    # field validator on age before and after type coertion
    @field_validator('age',mode='after')
    @classmethod
    def age_validator(cls,value):
        if 0 < value < 100:
            return value
        else:
            raise TypeError('Age Shoulb be in between 0 to 100')

def insert_patient_data(patient:Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print('inserted data')
    
    
    
patient_info = {'name':'atiq','email':'abc@ubl.com','age':30,'weight':'33.3','married':True,'contect':{'phone':'0000000'}}
patient1= Patient(**patient_info)

# step 3 to send the pydantic object to the function above
insert_patient_data(patient1)