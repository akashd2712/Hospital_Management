from pydantic import BaseModel

class Appointment(BaseModel):
    patient_id: int
    doctor_id: int
    date: str