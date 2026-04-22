from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from ..db.database import get_db
from ..db import models
from ..schemas.auth import LoginRequest

router = APIRouter()

@router.post("/login")
def login(datos_login: LoginRequest, db: Session = Depends(get_db)):
    usuario = db.query(models.Usuario).filter(models.Usuario.username == datos_login.username).first()
    
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    

    if datos_login.password != usuario.password:
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    return {
        "status": "success",
        "mensaje": "¡Bienvenido!",
        "user": {
            "username": usuario.username,
            "password": usuario.password
        }
    }
