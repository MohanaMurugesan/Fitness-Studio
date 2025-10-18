from database import SessionLocal
from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from utils.jwt import verify_access_token
from fastapi import HTTPException
from models.profile import Profile

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session,Depends(get_db)]


oauth2_scheme = OAuth2PasswordBearer(tokenUrl = "/login")

def get_current_user(db:db_dependency,token:str = Depends(oauth2_scheme)):
    user_id = verify_access_token(token)

    if not user_id:
        raise HTTPException(status_code = 401,detail = "Invalid authentication credentials")
    
    import uuid
    user_uuid = uuid.UUID(user_id)
    user = db.query(Profile).filter(Profile.id == user_uuid).first()

    if not user:
        raise HTTPException(status_code=401,detail="User not found")
    
    return user


user_dependency = Annotated[dict,Depends(get_current_user)]