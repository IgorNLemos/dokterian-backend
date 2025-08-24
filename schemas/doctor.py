from pydantic import BaseModel
from datetime import date
    
class DoctorBase(BaseModel):
    id: int
    name: str
    birthdate: date | None = None
    email: str
    phone: str
    speciality: str
    crm: str
    cpf: str
    address: list[str] | None = None
    rating: float | None = None
    is_available: bool = True
    
    class Config:
        from_attributes = True
    
class DoctorCreate(BaseModel):
    name: str
    birthdate: date | None = None
    email: str
    phone: str
    speciality: str
    crm: str
    cpf: str
    address: list[str] | None = None
    rating: float | None = None
    is_available: bool = True