from database import Base
from sqlalchemy import Column,UUID,String,DateTime
from sqlalchemy.orm import relationship
import uuid
from sqlalchemy.sql import func


class Profile(Base):
    __tablename__ = "profile"

    id = Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    name = Column(String , nullable=False)
    email = Column(String,nullable=False,unique=True)
    password = Column(String,nullable=False)
    created_at = Column(DateTime,server_default=func.now())
    last_login = Column(DateTime,server_default=func.now())
    

