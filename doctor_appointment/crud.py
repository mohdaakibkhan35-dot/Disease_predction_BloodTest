from sqlalchemy.orm import Session
import models, schemas

def get_patients(db: Session):
    return db.query(models.patient).all()



def get_patient(db: Session, patient_id: int):
    return(
        db
        .query(models.patient)
        .filter(models.patient.id == patient_id)
        .first()
    )


def create_patient(db: Session, patient: schemas.createpatient):
    db_patient = models.patient(
        name=patient.name,
        age=patient.age,
        gender=patient.gender,
        adress=patient.adress,
        phone_number=patient.phone_number
    )
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

def update_patient(db:Session,patient_id:int,update_patient:schemas.updatepatient):
    db_patient = db.query(models.patient).filter(models.patient.id == patient_id).first()
    if db_patient:
        db_patient.name = update_patient.name
        db_patient.age = update_patient.age
        db_patient.gender = update_patient.gender
        db_patient.adress = update_patient.adress
        db_patient.phone_number = update_patient.phone_number
        db.commit()
        db.refresh(db_patient)
    return db_patient

def delete_patient(db: Session, patient_id: int):
    db_patient = db.query(models.patient).filter(models.patient.id == patient_id).first()
    if db_patient:
        db.delete(db_patient)
        db.commit()
    return db_patient