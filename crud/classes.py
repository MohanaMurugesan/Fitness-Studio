from models.classes import Class_Data, Booking
from models.profile import Profile
from sqlalchemy.orm import Session
from datetime import datetime, timezone
import uuid

def create_class(db: Session, name: str, dateTime: datetime, instructor: str, availableSlots: int, created_by: str):
    import uuid
    creator_uuid = uuid.UUID(created_by)
    
    new_class = Class_Data(
        name = name,
        dateTime = dateTime,
        instructor = instructor,
        availableSlots = availableSlots,
        created_by = creator_uuid
    )
    
    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    
    return new_class

def get_all_classes(db: Session):
    classes = db.query(Class_Data).filter(Class_Data.dateTime > datetime.now(timezone.utc)).all()
    return classes

def get_class_by_id(db: Session, class_id: str):
    class_uuid = uuid.UUID(class_id)
    class_obj = db.query(Class_Data).filter(Class_Data.id == class_uuid).first()
    return class_obj

def delete_class(db: Session, class_id: str, user_id: str):
    class_uuid = uuid.UUID(class_id)
    user_uuid = uuid.UUID(user_id)
    
    class_obj = db.query(Class_Data).filter(Class_Data.id == class_uuid).first()
    if not class_obj:
        return None, "Class not found"
    
    if class_obj.created_by != user_uuid:
        return None, "You can only delete classes you created"

    db.query(Booking).filter(Booking.class_id == class_uuid).delete()

    db.delete(class_obj)
    db.commit()

    return True, "Class deleted successfully"

def create_booking(db: Session, class_id: str, user_id: str, client_name: str, client_email: str):
    
    class_uuid = uuid.UUID(class_id)
    user_uuid = uuid.UUID(user_id)
    
    class_obj = db.query(Class_Data).filter(Class_Data.id == class_uuid).first()
    if not class_obj:
        return None, "Class not found"
    
    if class_obj.availableSlots <= 0:
        return None, "No available slots"
    
    existing_booking = db.query(Booking).filter(
        Booking.class_id == class_uuid,
        Booking.user_id == user_uuid
    ).first()
    
    if existing_booking:
        return None, "You have already booked this class"
    
    new_booking = Booking(
        class_id = class_uuid,
        user_id = user_uuid,
        client_name = client_name,
        client_email = client_email
    )
    
    class_obj.availableSlots -= 1
    
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    
    return new_booking, "Booking successful"

def get_user_bookings(db: Session, user_id: str):
    user_uuid = uuid.UUID(user_id)
    bookings = db.query(Booking).filter(Booking.user_id == user_uuid).all()
    return bookings

def get_booking_by_id(db: Session, booking_id: str):
    booking_uuid = uuid.UUID(booking_id)
    booking = db.query(Booking).filter(Booking.id == booking_uuid).first()
    return booking

def cancel_booking(db: Session, booking_id: str, user_id: str):
    booking_uuid = uuid.UUID(booking_id)
    user_uuid = uuid.UUID(user_id)
    
    booking = db.query(Booking).filter(
        Booking.id == booking_uuid,
        Booking.user_id == user_uuid
    ).first()
    
    if not booking:
        return None, "Booking not found"
    
    class_obj = db.query(Class_Data).filter(Class_Data.id == booking.class_id).first()
    if class_obj:
        class_obj.availableSlots += 1
    
    db.delete(booking)
    db.commit()
    
    return True, "Booking cancelled successfully"







