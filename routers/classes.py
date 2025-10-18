from fastapi import APIRouter,HTTPException,status
from crud import classes
from dependencies import db_dependency,user_dependency
from schemas.classes import ClassCreate, ClassResponse, BookingCreate, BookingResponse
from typing import List

router = APIRouter(
    prefix = "/classes",
    tags=["classes"]
)

@router.post("/", response_model=ClassResponse, status_code=status.HTTP_201_CREATED)
def create_class_endpoint(class_data: ClassCreate, db: db_dependency, user: user_dependency):
    new_class = classes.create_class(
        db, 
        class_data.name, 
        class_data.dateTime, 
        class_data.instructor, 
        class_data.availableSlots,
        str(user.id)
    )
    return new_class

@router.get("/", response_model=List[ClassResponse])
def get_all_classes_endpoint(db: db_dependency):
    classes_list = classes.get_all_classes(db)
    return classes_list

@router.post("/book", response_model=BookingResponse, status_code=status.HTTP_201_CREATED)
def book_class_endpoint(booking_data: BookingCreate, db: db_dependency, user: user_dependency):
    result, message = classes.create_booking(
        db, 
        booking_data.class_id, 
        str(user.id), 
        booking_data.client_name, 
        booking_data.client_email
    )
    if not result:
        raise HTTPException(status_code=400, detail=message)
    return result

@router.get("/bookings", response_model=List[BookingResponse])
def get_user_bookings_endpoint(db: db_dependency, user: user_dependency):
    bookings = classes.get_user_bookings(db, str(user.id))
    return bookings

@router.delete("/{class_id}")
def delete_class_endpoint(class_id: str, db: db_dependency, user: user_dependency):
    ok, message = classes.delete_class(db, class_id, str(user.id))
    if not ok:
        raise HTTPException(status_code=403, detail=message)
    return {"message": message}