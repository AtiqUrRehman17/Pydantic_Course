# step 1 to define pydantic model for the schema
from pydantic import BaseModel,EmailStr,AnyUrl,computed_field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:str 
    age:int
    email:EmailStr
    weight : float
    height:float
    married : bool
    contact_details:Dict[str,str]
    
    @computed_field
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    
def insert_patient_data(patient:Patient):
    
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print('BMI',patient.bmi)
    print('inserted data')
    
patient_info = {'name':'atiq','email':'abc@ubl.com','age':70,'weight':63,'height':22.2,'married':True,'contact_details':{'phone':'0000000','emergency':'23232'}}
patient1= Patient(**patient_info)

# step 3 to send the pydantic object to the function above
insert_patient_data(patient1)