from pydantic import BaseModel
from typing import Literal

class Solicitud(BaseModel):

    categoria: Literal["reclamo", "consulta", "agendamiento", "cotizacion", "otro"]
    urgencia: Literal["alta", "media", "baja"]
    nombre: str|None = None
    telefono: str|None = None
    resumen: str

solicitud_001 = Solicitud(categoria="consulta",urgencia="baja",nombre="elías",telefono="953126948",resumen="tengo problema con el chat")
solicitud_003 = Solicitud(categoria="consulta", urgencia="baja", telefono="953126948", resumen="tengo problema con el chat")

print(solicitud_003.nombre)

