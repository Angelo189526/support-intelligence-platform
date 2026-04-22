from sqlalchemy import Column, Integer, String, DateTime
from .database import Base
import datetime

class Usuario(Base):
    __tablename__ = "users"  # Debe ser igual a como sale en DBeaver

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(50))
    client = Column(String(100), nullable=True)
    fecha_registro = Column(DateTime, default=datetime.datetime.utcnow)
    actualizado = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

# Si tienes otra clase llamada Caso, defínela aquí abajo también
class Caso(Base):
    __tablename__ = "casos"
    id = Column(Integer, primary_key=True, index=True)
    # ... resto de columnas de tus casos