from sqlalchemy import Column, Integer, String, DateTime
from .database import Base
import datetime

class Caso(Base):
    __tablename__ = "casos"

    id = Column(Integer, primary_key=True, index=True)
    nombre_caso = Column(String(255))
    descripcion = Column(String(500))
    cliente = Column(String(100))
    dificultad = Column(String(50))
    fecha_creacion = Column(DateTime, default=datetime.datetime.utcnow)