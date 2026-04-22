from pydantic import BaseModel, EmailStr

class LoginRequest(BaseModel):
    username: EmailStr  # Valida que sea un correo
    password: str       # Texto plano por ahora