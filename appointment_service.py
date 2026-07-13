from sqlalchemy.orm import Session
from fastapi import HTTPException
from models import AppointmentModel
from schemas import CreateAppoitmentDTO
from sqlalchemy.exc import SQLAlchemyError

#lay danh sach toan bo
def get_all_team (db:Session):
    return db.query(AppointmentModel).all()
                                   

def get_appointment(db: Session, appointment_id: int):
    result = db.query(AppointmentModel).filter(AppointmentModel.id == appointment_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail="ID  không tồn tại")
    return result 




    #timkiem gan dung
def find_name(db:Session,status:str):
    return db.query(AppointmentModel).filter(AppointmentModel.status.like(f"%{status}")).all()
