from fastapi import APIRouter
from fastapi.responses import JSONResponse
import logging
from email.message import EmailMessage
import os
from typing import Dict
from dotenv import load_dotenv
import aiosmtplib

from schemas import RecuperacionForm

load_dotenv()

logger = logging.getLogger("uvicorn")

router = APIRouter(tags=["recuperacion"])

EMAIL_FROM = os.getenv("EMAIL_FROM")
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")
SMTP_HOST = os.getenv("SMTP_HOST", "smtp.office365.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))


def generar_contenido_email_recuperacion(nombre: str, apellido: str) -> Dict[str, str]:
    asunto = "Solicitud de Reinicio de Contraseña"
    
    cuerpo = f"""
    <html>
        <body>
            <p>Hola {apellido} {nombre},</p>
            <p>Recibimos tu solicitud de reinicio de contraseña. En breve lo atenderemos.</p>
            <br>
            <p>Saludos,</p>
            <p>El equipo de Mortadela</p>
        </body>
    </html>
    """
    
    return {
        "asunto": asunto,
        "cuerpo": cuerpo
    }


async def enviar_email_recuperacion(destinatario: str, nombre: str, apellido: str) -> bool:
    if not all([EMAIL_FROM, SMTP_USER, SMTP_PASS]):
        logger.error("Error: Credenciales de email no configuradas.")
        return False
    
    assert EMAIL_FROM is not None
    assert SMTP_USER is not None
    assert SMTP_PASS is not None
    
    contenido = generar_contenido_email_recuperacion(nombre, apellido)
    
    message = EmailMessage()
    message["Subject"] = contenido["asunto"]
    message["From"] = EMAIL_FROM
    message["To"] = destinatario
    
    message.set_content("Email en formato HTML - utilizar cliente con soporte para HTML")
    message.add_alternative(contenido["cuerpo"], subtype="html")
    
    try:
        async with aiosmtplib.SMTP(hostname=SMTP_HOST, port=SMTP_PORT, start_tls=True) as smtp:
            await smtp.login(SMTP_USER, SMTP_PASS)
            await smtp.sendmail(EMAIL_FROM, [destinatario], message.as_string())
        
        logger.info(f"Email de recuperación enviado exitosamente a {destinatario}")
        return True
        
    except Exception as e:
        logger.error(f"Error al enviar email de recuperación a {destinatario}: {e}")
        return False


@router.post("/recuperacion")
async def enviar_recuperacion(data: RecuperacionForm):
    try:
        exito = await enviar_email_recuperacion(
            destinatario=data.email,
            nombre=data.nombre,
            apellido=data.apellido
        )
        
        if exito:
            return JSONResponse(
                content={
                    "success": True,
                    "message": "Email de recuperación enviado exitosamente"
                },
                status_code=200
            )
        else:
            return JSONResponse(
                content={
                    "success": False,
                    "error": "Error al enviar el email de recuperación"
                },
                status_code=500
            )
            
    except Exception as e:
        logger.error(f"Error en endpoint de recuperación: {e}")
        return JSONResponse(
            content={
                "success": False,
                "error": f"Error al procesar la solicitud: {str(e)}"
            },
            status_code=500
        )