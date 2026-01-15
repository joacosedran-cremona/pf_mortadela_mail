from typing import Dict

class EmailService:
    @staticmethod
    def generar_contenido_email(nombre: str, apellido: str, selector: str, descripcion: str) -> Dict[str, str]:
        """Convierte los datos del reclamo a formato de email"""
        asunto = f"Nuevo Reclamo - {selector}"
        
        cuerpo = f"""
        <html>
            <body>
                <h2>Nuevo Reclamo Recibido</h2>
                <p><strong>Nombre:</strong> {nombre} {apellido}</p>
                <p><strong>Categoría:</strong> {selector}</p>
                <p><strong>Descripción:</strong></p>
                <p>{descripcion}</p>
            </body>
        </html>
        """
        
        return {
            "asunto": asunto,
            "cuerpo": cuerpo
        }