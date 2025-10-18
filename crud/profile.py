from models.profile import Profile
from passlib.context import CryptContext

password_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def registration(db,email : str,password:str,name : str):

    new_user = db.query(Profile).filter(Profile.email == email).first()

    if new_user:
        return None         # email already exist
    
    
    hashed_password = password_context.hash(password)

    new_data = Profile(
        name = name,
        email = email,
        password = hashed_password
    )

    db.add(new_data)
    db.commit()

    return new_data

    
