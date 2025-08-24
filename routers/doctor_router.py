from typing import List
from fastapi import APIRouter, Depends
from schemas.doctor import DoctorBase, DoctorCreate
from services.doctor_service import DoctorService
from dependencies import get_doctor_service


router = APIRouter()

@router.get("/doctors", response_model=list[DoctorBase])
def get_doctors(service: DoctorService = Depends(get_doctor_service)) -> List[DoctorBase]:
    
    # Search data from Service returning DoctorDB model
    doctors_db = service.get_all_doctors()
    
    # Converts SQLAlchemy model into Pydantic schema
    doctors_response = [DoctorBase.model_validate(doctor) for doctor in doctors_db]
    return  doctors_response

@router.post("/doctors", response_model=DoctorBase)
def create_doctor(doctor: DoctorCreate, service: DoctorService  = Depends(get_doctor_service)) -> DoctorBase:
    
    # Service returns DoctorDB
    doctor_db = service.create_doctor(doctor)
    
    return DoctorBase.model_validate(doctor_db)

