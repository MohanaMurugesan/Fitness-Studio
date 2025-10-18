from fastapi import FastAPI
from routers import profile,classes,auth
from database import Base,engine

app = FastAPI(title="Fitness Studio API", version="1.0.0")

Base.metadata.create_all(bind=engine)

app.include_router(profile.router)
app.include_router(classes.router)
app.include_router(auth.router)