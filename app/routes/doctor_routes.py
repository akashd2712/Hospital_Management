from fastapi import APIRouter
from app.models.doctor import Doctor

router = APIRouter(prefix="/doctors", tags=["Doctors"])

doctors = []

@router.post("/")
def add_doctor(doctor: Doctor):
    doctors.append(doctor)
    return {"message": "Doctor Added", "data": doctor}

@router.get("/")
def get_doctors():
    return doctors