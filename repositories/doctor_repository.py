from typing import List, Optional
from models.doctor import DoctorDB
from schemas.doctor import DoctorCreate
from sqlalchemy.orm import Session


class DoctorRepository:
    def __init__(self, db : Session) -> None:
        self.db = db
         
    def get_all_doctors(self) -> List[DoctorDB]:
        return self.db.query(DoctorDB).all()
    
    def get_by_crm(self, crm:str) -> List[DoctorDB]:
        return self.db.query(DoctorDB).filter(DoctorDB.crm == crm).all()
    
    def get_by_cpf(self, cpf:str) -> List[DoctorDB]:
        return self.db.query(DoctorDB).filter(DoctorDB.cpf == cpf).all()
        
    def get_by_name_words(self, name: str) -> List[DoctorDB]:
     # Search for doctors by words in their name (order irrelevant)
      words = name.strip().split()
      if not words:
          return []
      
      # Create filters for each word
      filters = []
      for word in words:
          filters.append(DoctorDB.name.ilike(f"%{word}%"))
          
      # All the filtes should be true (AND)
      return self.db.query(DoctorDB).filter(*filters).all()
    
          
    def save(self, doctor: DoctorCreate) -> DoctorDB:
        new_doctor = DoctorDB(**doctor.model_dump())
        self.db.add(new_doctor)
        self.db.commit()
        self.db.refresh(new_doctor)
        return new_doctor