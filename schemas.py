from pydantic import BaseModel, EmailStr

class ReclamoForm(BaseModel):
    nombre: str
    apellido: str
    area: str
    reporte: str
    email: EmailStr