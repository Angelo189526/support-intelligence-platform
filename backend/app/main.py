from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import auth  # Importamos tu archivo de rutas
from .db import models
from .db.database import engine


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Support Intelligence API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api", tags=["Autenticación"])

@app.get("/")
def home():
    return {"message": "Servidor activo"}
