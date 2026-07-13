from fastapi import FastAPI,status,Depends
from database import Base, engine, get_db
from models import AppointmentModel
from sqlalchemy.orm import Session
import appointment_service
from schemas import CreateAppoitmentDTO

app = FastAPI(
    title= "API QUAN LY WORLD CUP"
)


#kienm tra trang thai
@app.get("/")
def get_root():
    return "Server dang hoat dong"


Base.metadata.create_all(bind=engine)

#api lay tat ca
@app.get("/appointments",status_code=status.HTTP_200_OK)
def get_all (db:Session = Depends(get_db)):
    appointment_data = appointment_service.get_all(db)
    return{
        "message":"Lay danh sach tat ca thanh cong",
        "data":appointment_data
    }
#api them moi 
@app.post("/appointment",status_code=status.HTTP_201_CREATED)
def new_appointment (appoinment:CreateAppoitmentDTO,db:Session=Depends(get_db)):
    appointment_data = appointment_service.create_team(db,appoinment)
    return{
        "Message":"Da them thanh cong",
        "Data": appointment_data 
    }

#api tim gan dung
@app.get("/appointment/",status_code=status.HTTP_200_OK)
def find_status(status:str,db:Session = Depends(get_db)):
    appointment_data  = appointment_service.find_status(db,status)
    return appointment_data 

@app.get("/appointments", status_code=status.HTTP_200_OK)
def team_sort(sort_name: str = "desc", db: Session = Depends(get_db)):
    appointment_data  = appointment_service.team_sort(db, sort_name)
    return {
        "message": "Danh sách đã sắp xếp",
        "data": appointment_data 
    }
#api lay chi tiet theo id
@app.get("/appointments/{appointments_id}",status_code=status.HTTP_200_OK)
def get_appointment (appointment_id = int,db:Session = Depends(get_db)):
    appointment_data  = appointment_service.get_team(db,appointment_id )
    return {
        "message": "Da tim thay",
        "data": appointment_data 
    }

#api xoa theo id
@app.delete("/appointments/{appointments_id}",status_code=status.HTTP_200_OK)
def delete_by_id(appointment_id:int,db:Session = Depends(get_db)):
    appointment_data  = appointment_service.delete_by_id(db,appointment_id)
    return{
        "Message":"Da xoa thanh cong",
        "data": appointment_data 
    }



#api sua theo id
@app.put("/appointments/{appointments_id}",status_code=status.HTTP_200_OK)
def update_team(appointment : CreateAppoitmentDTO, appointments_id: int, db: Session = Depends(get_db)):
   appointment_data =appointment_service.update_team(db,appointments_id,appointment)
   return{
        "Message": "Cap nhat thanh cong",
        "Data": appointment_data 
    }