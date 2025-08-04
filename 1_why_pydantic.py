# step 1 to define pydantic model for the schema
from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:str = Annotated[str,Field(max_length=50,title='Name of the patinet',description='Give name of the patinet less then 50 chars',examples=['Atiq','khan'])]
    email :EmailStr
    linkdin_url : AnyUrl
    age:int
    weight : float = Field(gt=0,lt=60)
    married : Annotated[bool,Field(default=None,description='Is the patient married or not')]
    allergies : Optional[List[str]] = None
    contect : Dict[str,str]
    # so step 1 complete to define the schema


def insert_patient_data(patient:Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contect)
    print('inserted data')

def update_patient_data(patient:Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contect)
    print(patient.email)
    print(patient.linkdin_url)
    print('update data')

# so step 2 make a object of the class
patient_info = {'name':'atiq','email':'abc@gmail.com','linkdin_url':'http://linkdin.com/234','age':30,'weight':33.3,'married':True,'contect':{'phone':'0000000'}} 
patient1= Patient(**patient_info)

# step 3 to send the pydantic object to the function above
update_patient_data(patient1)