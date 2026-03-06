
from sqlalchemy import Column, Integer , String
import database


class patient(database.Base):
    __tablename__ = "patient"
    id = Column(Integer, primary_key=True, index = True)
    name = Column(String(50), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(10),nullable=False)
    adress = Column(String(100), nullable=False)
    phone_number = Column(String(20), nullable=False)

class doctor(database.Base):
    __tablename__ = "doctor"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    specialization = Column(String(100), nullable=False)
    degree = Column(String(100), nullable=False)


class appointment(database.Base):
    __tablename__ = "appointment"
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, nullable=False)
    doctor_id = Column(Integer, nullable=False)
    appointment_date = Column(String(20), nullable=False)
