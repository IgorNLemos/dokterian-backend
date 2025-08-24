from sqlalchemy import Column, Integer, String, Float, Boolean, Date
from sqlalchemy.dialects.postgresql import ARRAY
from base import Base

# Defines the DoctorDB model
class DoctorDB(Base):
    __tablename__ = 'doctors'
    id = Column(Integer, primary_key = True, autoincrement=True)
    name = Column(String, nullable=False)
    birthdate = Column(Date, nullable=True)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    speciality = Column(String, nullable=False)
    crm = Column(String, nullable=False)
    cpf = Column(String, nullable=False)
    address = Column(ARRAY(String), nullable=True)
    rating = Column(Float, nullable=True)
    is_available = Column(Boolean, default=True)
    