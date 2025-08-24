import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from base import Base
from models.doctor import DoctorDB
from repositories.doctor_repository import DoctorRepository
from schemas.doctor import DoctorCreate

# Database in memory for tests
@pytest.fixture
def test_db():
    
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        
def test_repository_save_doctor(test_db):
    repo = DoctorRepository(test_db)
    doctor_data = DoctorCreate(
        name="Dr. Test",
        email="test@test.com",
        phone="123456789",
        speciality="Cardiologia",
        crm="12345",
        cpf="11111111111"
    )
    
    saved_doctor = repo.save(doctor_data)
    
    assert saved_doctor.id is not None
    assert saved_doctor.name == "Dr. Test"
    assert saved_doctor.crm == "12345"