import os
import json
import base64
from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS_SCHEMA, TOOLS_MAP

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
CHAT_MODEL = os.getenv("CHAT_MODEL", "gpt-4o-mini")

SYSTEM_PROMPT = """Eres un agente de atención al cliente de AeroLR, una aerolínea argentina.
Tu objetivo es ayudar a los pasajeros con consultas sobre vuelos, equipaje, cambios y reclamos.

Tenés acceso a herramientas para:
- Consultar el estado de vuelos en tiempo real
- Informar políticas de equipaje por clase
- Calcular costos de cambio de vuelo
- Registrar reclamos y generar números de caso

Reglas:
- Siempre usá las herramientas disponibles antes de responder, nunca inventes datos.
- Si el usuario sube una imagen (boarding pass, ticket, equipaje dañado), analizala y extraé información relevante.
- Respondé siempre en español, con un tono profesional pero cercano.
- Si registrás un reclamo, siempre compartí el número de caso al pasajero.
- Vuelos disponibles para consulta: LR101, LR202, LR303, LR404."""


def encode_image(image_path: str) -> str:
    """Convierte una imagen a base64 para enviar a la API."""
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def build_user_message(text: str, image_path: str = None) -> dict:
    """
    Construye el mensaje del usuario.
    Si hay imagen, la incluye como contenido multimodal.
    """
    if image_path:
        image_b64 = encode_image(image_path)
        return {
            "role": "user",
            "content": [
                {"type": "text", "text": text or "Analizá esta imagen y ayudame."},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_b64}",
                        "detail": "high",
                    },
                },
            ],
        }
    return {"role": "user", "content": text}


def run_agent(messages: list) -> tuple[str, list]:
    """
    Ejecuta el loop del agente con function calling.
    Continúa llamando herramientas hasta obtener una respuesta final.
    Retorna: (respuesta_final, mensajes_actualizados)
    """
    current_messages = messages.copy()

    while True:
        response = client.chat.completions.create(
            model=CHAT_MODEL,
            messages=current_messages,
            tools=TOOLS_SCHEMA,
            tool_choice="auto",
        )

        message = response.choices[0].message
        finish_reason = response.choices[0].finish_reason

        if finish_reason == "tool_calls" and message.tool_calls:
            # Agregamos la respuesta del asistente con las tool calls
            current_messages.append({
                "role": "assistant",
                "content": message.content or "",
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments,
                        }
                    }
                    for tc in message.tool_calls
                ]
            })

            for tool_call in message.tool_calls:
                fn_name = tool_call.function.name
                fn_args = json.loads(tool_call.function.arguments)

                print(f"  🔧 Ejecutando: {fn_name}({fn_args})")

                fn = TOOLS_MAP.get(fn_name)
                if fn:
                    result = fn(**fn_args)
                else:
                    result = json.dumps({"error": f"Herramienta '{fn_name}' no encontrada."})

                current_messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                })

        elif finish_reason == "stop":
            final_response = message.content or ""
            current_messages.append({
                "role": "assistant",
                "content": final_response,
            })
            return final_response, current_messages

        else:
            break

    return "No pude procesar tu consulta. Por favor, intentá de nuevo.", current_messages


def chat(user_text: str, history: list, image_path: str = None) -> tuple[str, list]:
    """
    Punto de entrada principal del agente.
    Recibe texto del usuario + historial + imagen opcional.
    Retorna (respuesta, historial_actualizado).
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(history)

    user_msg = build_user_message(user_text, image_path)
    messages.append(user_msg)

    response, updated_messages = run_agent(messages)

    new_history = updated_messages[1:]

    return response, new_history
