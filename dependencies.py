
from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db
from repositories.doctor_repository import DoctorRepository
from services.doctor_service import DoctorService

def get_doctor_repository(db: Session = Depends(get_db)):
    return DoctorRepository(db)

def get_doctor_service(repo: DoctorRepository = Depends(get_doctor_repository)) -> DoctorService:
    return DoctorService(repo)