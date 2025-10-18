from fastapi import APIRouter,status,Response,HTTPException,Depends,Request
from dependencies import db_dependency
from fastapi.security import OAuth2PasswordRequestForm
from crud.auth import get_user_by_name,verify_password,save_refresh_token,get_valid_refresh_token,revoke_refresh_token
from utils.jwt import create_access_token,create_refresh_token
from datetime import timedelta,datetime,timezone
from jose import jwt,JWTError
import os
from dotenv import load_dotenv
from models.tokens import RefreshToken

router = APIRouter()

load_dotenv()

SECRET_KEY = os.getenv("JWT_SECRET_KEY")
ALGORITHM=os.getenv("JWT_ALGORITHM")

@router.post("/login",status_code=status.HTTP_200_OK)
def  login(db:db_dependency,response:Response,form_data:OAuth2PasswordRequestForm = Depends()):
    user = get_user_by_name(db,form_data.username)

    if not user or not verify_password(form_data.password,user.password):
        raise HTTPException(status_code=401,detail="Invalid username or password")
    
    access_token = create_access_token(user.id,timedelta(minutes=20))
    refresh_token = create_refresh_token(user.id,timedelta(days=7))

    save_refresh_token(db,refresh_token,user.id,timedelta(days=7))

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=True,
        samesite="strict",
        path="/"
    )

    return {
        'access_token':access_token,
        'token_type':'bearer'
        }


@router.post("/refresh")
def refresh_access_token(db:db_dependency,request: Request,response:Response):
    refresh_cookie_token = request.cookies.get("refresh_token")

    if not refresh_cookie_token :
        raise HTTPException(status_code=401,detail="Missing refresh token")
    
    db_token=get_valid_refresh_token(db,refresh_cookie_token) 

    if not db_token:
        raise HTTPException(status_code=401,detail="Invalid or expired refresh token")

    try:
        payload = jwt.decode(refresh_cookie_token,SECRET_KEY,algorithms=[ALGORITHM])
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401,detail="Invalid token type")
        
        user_id = payload.get("sub")
        new_access_token=create_access_token(user_id,timedelta(minutes=20))

        # Rotate refresh token
        new_refresh_jwt=create_refresh_token(user_id,timedelta(days=7))
        db_token.token = new_refresh_jwt
        db_token.expires_at = datetime.now(timezone.utc) + timedelta(days=7)
        db.commit()


        response.set_cookie(
            key = "refresh_token",
            value=new_refresh_jwt,
            httponly=True,
            secure=True,
            samesite="strict",
            path="/"
        )

        return {
            "access_token":new_access_token,
            "token_type":"bearer"
        }
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired refresh token"
        )


@router.post("/logout",status_code=status.HTTP_200_OK)
def logout(request:Request,db:db_dependency,response:Response):
    refresh_token = request.cookies.get("refresh_token")

    if not refresh_token:
        raise HTTPException(status_code=401,detail="Refresh token missing")

    db.query(RefreshToken).filter(RefreshToken.token == refresh_token).first()

    revoke_refresh_token(db,refresh_token)

    response.delete_cookie(key = "refresh_token",path="/")
    
    return {"message" : "Logged out successfully"}
