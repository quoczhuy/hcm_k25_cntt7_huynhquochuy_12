from pydantic import BaseModel

class CreateAppoitmentDTO(BaseModel):
    patient_name:str
    doctor_name:str
    appointment_date:str
    status:str