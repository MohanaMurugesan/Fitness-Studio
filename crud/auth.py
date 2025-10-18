from models.profile import Profile
from models.tokens import RefreshToken
from datetime import datetime,timezone,timedelta
from .profile import password_context


def get_user_by_name(db,name:str):
    return db.query(Profile).filter(Profile.name == name).first()

def verify_password(password:str,hashed_password:str):
    return password_context.verify(password,hashed_password)

def save_refresh_token(db,token:str,user_id:str,expiry:timedelta):
    refresh_token=RefreshToken(
        token = token,
        user_id = user_id,
        expires_at = datetime.now(timezone.utc)+expiry
    )
    db.add(refresh_token)
    db.commit()
    return refresh_token

def get_valid_refresh_token(db,token:str):
    return db.query(RefreshToken).filter(
        RefreshToken.token == token,
        RefreshToken.revoked == False,
        RefreshToken.expires_at > datetime.now(timezone.utc)
    ).first()

def revoke_refresh_token(db,token : str):
    db_token = db.query(RefreshToken).filter(RefreshToken.token == token).first()
    if db_token:
        db_token.revoked = True
        db_token.expires_at = datetime.now(timezone.utc)
        db.commit()