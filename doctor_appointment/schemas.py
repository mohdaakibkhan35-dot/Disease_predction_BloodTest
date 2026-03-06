from pydantic import BaseModel

class patientBase(BaseModel):
    name:str
    age : int
    gender : str
    adress : str
    phone_number : str

class createpatient(patientBase):
    pass

class updatepatient(patientBase):
    pass

class outpatient(patientBase):
    id: int


class config:
        orm_mode = True



class Doctorbase(BaseModel):
    name:str
    specialization : str
    degree : str

class createdoctor(Doctorbase):
    pass
class updatedoctor(Doctorbase):
    pass
class outdoctor(Doctorbase):
    id: int

class Appointmentbase(BaseModel):
    patient_id : int
    doctor_id : int
    appointment_date : str

class createappointment(Appointmentbase):
    pass
class updateappointment(Appointmentbase):
    pass
class outappointment(Appointmentbase):
    id: int