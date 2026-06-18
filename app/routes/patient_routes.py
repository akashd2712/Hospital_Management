from fastapi import APIRouter
from app.models.patient import Patient

router = APIRouter(prefix="/patients", tags=["Patients"])

patients = []

@router.post("/")
def add_patient(patient: Patient):
    patients.append(patient)
    return {"message": "Patient Added", "data": patient}

@router.get("/")
def get_patients():
    return patients