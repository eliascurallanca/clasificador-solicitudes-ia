import json
from typing import Literal

from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError

load_dotenv()                      # carga ANTHROPIC_API_KEY desde .env
client = Anthropic()


class Solicitud(BaseModel):
    categoria: Literal["reclamo", "consulta", "agendamiento", "cotizacion", "otro"]
    urgencia: Literal["alta", "media", "baja"]
    nombre: str | None = None
    telefono: str | None = None
    resumen: str


# El schema convertido a texto; ensure_ascii=False conserva tildes y ñ
ESQUEMA = json.dumps(Solicitud.model_json_schema(), ensure_ascii=False)

# System prompt: las reglas fijas que el LLM sigue en cada llamada
INSTRUCCIONES = f"""Eres un clasificador de solicitudes de clientes.
Responde SOLO con un objeto JSON que cumpla este schema:
{ESQUEMA}

Reglas:
- Si un dato (nombre, teléfono) no aparece en el texto, usa null. No lo inventes.
- No escribas nada antes ni después del JSON. No uses bloques de código.
"""


def clasificar(texto: str) -> Solicitud:
    """Envía el texto al LLM y devuelve una Solicitud validada."""
    respuesta = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=500,
        system=INSTRUCCIONES,                            # reglas → system
        messages=[{"role": "user", "content": texto}],   # dato variable → user
    )
    texto_json = respuesta.content[0].text               # el primer bloque es el texto
    return Solicitud.model_validate_json(texto_json)     # si no cumple, lanza ValidationError


if __name__ == "__main__":   # solo corre si ejecutas este archivo directamente
    ejemplo = "Necesito hora para el jueves en la mañana, es urgente. Pedro."
    try:
        solicitud = clasificar(ejemplo)
        print(solicitud.model_dump_json(indent=2))
    except ValidationError as error:
        print("El LLM devolvió algo inválido:")
        print(error)