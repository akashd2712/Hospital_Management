from fastapi import APIRouter
from app.models.appointment import Appointment

router = APIRouter(prefix="/appointments", tags=["Appointments"])

appointments = []

@router.post("/")
def book_appointment(appointment: Appointment):
    appointments.append(appointment)
    return {"message": "Appointment Booked", "data": appointment}

@router.get("/")
def get_appointments():
    return appointments