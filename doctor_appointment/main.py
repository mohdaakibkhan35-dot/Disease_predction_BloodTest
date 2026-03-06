from fastapi import FastAPI,HTTPException,Depends
from database import Base, engine,sessionLocal
from typing import List
from sqlalchemy.orm import Session
import models, schemas, crud

Base.metadata.create_all(bind = engine)

app = FastAPI()

# add Dependencies
def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()
# get all patient 
@app.get("/patients",response_model=List[schemas.outpatient])
def get_patirnts(db: Session = Depends(get_db)):
    return crud.get_patients(db)
 
# single patient get 
@app.get("/patients/{patient_id}",response_model=schemas.outpatient)
def get_patient(patient_id:int, db: Session = Depends(get_db)):
    db_patient = crud.get_patient(db, patient_id)
    if db_patient is None:
        raise HTTPException(status_code=404, detail= "patient not found")
    return db_patient

# create patient
@app.post("/patient",response_model=schemas.outpatient)
def create_patient(patient: schemas.createpatient, db: Session = Depends(get_db)):
    return crud.create_patient(db, patient)

# update patient
@app.put("/update_patient/{patient_id}",response_model=schemas.outpatient)
def update_patient(patient_id:int, update_patient: schemas.updatepatient, db: Session  = Depends(get_db)):

    db_patient = crud.update_patient(db, patient_id)
    if db_patient is None:
        raise HTTPException(status_code=404, detail= "patient not found")
    return db_patient

# delete patient
@app.delete("/delete_patient/{patient_id}")
def delete_patient(patient_id:int, db: Session = Depends(get_db)):
    db_patient = crud.delete_patient(db, patient_id)
    if db_patient is None:
        raise HTTPException(status_code=404, detail= "patient not found")
    return {"detail": "patient deleted successfully"}            
