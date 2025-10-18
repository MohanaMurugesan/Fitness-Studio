from database import Base
from sqlalchemy import Column,UUID,String,DateTime,Integer,ForeignKey
import uuid
from datetime import datetime,timezone

class Class_Data(Base):
    __tablename__ = "class_list"

    id = Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    name = Column(String,nullable=False)
    dateTime = Column(DateTime,nullable=False)
    instructor = Column(String,nullable=False)
    availableSlots = Column(Integer,nullable=False)
    created_by = Column(UUID(as_uuid=True),ForeignKey('profile.id',ondelete='CASCADE'),nullable=False)
    created_at = Column(DateTime,default=datetime.now(timezone.utc))

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    class_id = Column(UUID(as_uuid=True),ForeignKey('class_list.id',ondelete='CASCADE'),nullable=False)
    user_id = Column(UUID(as_uuid=True),ForeignKey('profile.id',ondelete='CASCADE'),nullable=False)
    client_name = Column(String,nullable=False)
    client_email = Column(String,nullable=False)
    created_at = Column(DateTime,default=datetime.now(timezone.utc))