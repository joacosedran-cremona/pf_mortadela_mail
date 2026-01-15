from pydantic import BaseModel, EmailStr

class ReclamoForm(BaseModel):
    nombre: str
    apellido: str
    selector: str
    descripcion: str
    email: EmailStr