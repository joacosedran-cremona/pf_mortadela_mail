from fastapi import APIRouter, status
from schemas import ReclamoForm
from routers.reclamos.email import EmailService

router = APIRouter(prefix="/reclamos", tags=["reclamos"])

@router.post("/crear", status_code=status.HTTP_201_CREATED)
async def crear_reclamo(reclamo: ReclamoForm):
    """
    Recibe los datos del formulario de reclamo y los convierte a email
    """
    # Generar contenido del email
    contenido = EmailService.generar_contenido_email(
        reclamo.nombre,
        reclamo.apellido,
        reclamo.selector,
        reclamo.descripcion
    )
    
    # TODO: Implementar lógica de envío de email
    # Aquí irá la integración con un servicio de email (SendGrid, SMTP, etc.)
    
    return {
        "mensaje": "Reclamo recibido correctamente",
        "asunto": contenido["asunto"]
    }