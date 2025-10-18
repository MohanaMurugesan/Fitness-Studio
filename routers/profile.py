from fastapi import APIRouter,HTTPException,status
from dependencies import db_dependency
from crud import profile
from schemas.profile import RegistrationModel

router= APIRouter(  
    prefix="/profiles",
    tags=["profiles"]
    )

@router.post("/signup",status_code=status.HTTP_201_CREATED)
def signup(db:db_dependency,register : RegistrationModel):
    new_record = profile.registration(db,register.email,register.password,register.name)
    
    if not new_record :
        raise HTTPException(status_code=400,detail = "Email already exist")
    
    return {"message":"User registered successfully"}



