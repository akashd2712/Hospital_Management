from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

patients = [
    {
        "id": 1,
        "name": "Akash",
        "age": 22,
        "disease": "Fever"
    }
]

class Patient(BaseModel):
    name: str
    age: int
    disease: str


@app.get("/")
def home():
    return {"message": "Hospital Management API"}


@app.get("/patients")
def get_patients():
    return {"patients": patients}


@app.get("/patients/{patient_id}")
def get_patient(patient_id: int):
    for patient in patients:
        if patient["id"] == patient_id:
            return patient
    return {"error": "Patient not found"}


@app.post("/patients")
def create_patient(patient: Patient):
    new_patient = {
        "id": len(patients) + 1,
        "name": patient.name,
        "age": patient.age,
        "disease": patient.disease
    }

    patients.append(new_patient)
    return new_patient