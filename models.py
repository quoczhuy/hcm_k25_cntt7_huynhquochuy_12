from database import Base
from sqlalchemy import Column,String,Integer


class AppointmentModel(Base):
    __tablename__= "appointment"
    id=Column(Integer,autoincrement=True,primary_key=True,index=True)
    patient_name= Column(String(100),nullable=False)
    doctor_name= Column(String(100),nullable=False)
    appointment_date = Column(String(20),nullable=False)
    status=Column(String(10),nullable=False)