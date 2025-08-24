from typing import List
from repositories.doctor_repository import DoctorRepository
from schemas.doctor import DoctorCreate
from models.doctor import DoctorDB
from fastapi import HTTPException


class DoctorService:
    def __init__(self, repo: DoctorRepository):
        self.repo = repo
    
    def get_all_doctors(self) -> List[DoctorDB]:
        return self.repo.get_all_doctors()
    
    def create_doctor(self, doctor: DoctorCreate) -> DoctorDB:
        
        # Business logic - Validations
        self._validate_crm(doctor.crm)
        self._validate_email(doctor.email)
        self._validate_unique_cpf(doctor.cpf)
        
        # Save if passed all validations    
        return self.repo.save(doctor)

    def _validate_crm(self, crm: str) -> None:
        if len(crm) < 5:
            raise HTTPException(status_code=400, detail="CRM deve ter pelo menos 5 dígitos")
        
    def _validate_email(self, email: str) -> None:
        if "@" not in email:
            raise HTTPException(status_code=400, detail="Email Inválido")
        
    def _validate_unique_cpf(self, cpf: str) -> None:
        existing_doctor = self.repo.get_by_cpf(cpf)
        if existing_doctor:
            raise HTTPException(status_code=400, detail="CPF já cadastrado")
        