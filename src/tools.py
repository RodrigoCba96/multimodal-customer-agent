import json
from datetime import datetime

#Datos ficticios de AeroLR

VUELOS = {
    "LR101": {
        "origen": "Buenos Aires (EZE)",
        "destino": "La Rioja (IRJ)",
        "salida": "08:30",
        "llegada": "10:05",
        "fecha": "2026-07-15",
        "estado": "A tiempo",
        "asientos_disponibles": 12,
        "precio_base": 45000,
    },
    "LR202": {
        "origen": "La Rioja (IRJ)",
        "destino": "Córdoba (COR)",
        "salida": "14:00",
        "llegada": "15:20",
        "fecha": "2026-07-15",
        "estado": "Demorado 30 min",
        "asientos_disponibles": 3,
        "precio_base": 32000,
    },
    "LR303": {
        "origen": "Buenos Aires (EZE)",
        "destino": "Mendoza (MDZ)",
        "salida": "19:45",
        "llegada": "21:30",
        "fecha": "2026-07-16",
        "estado": "A tiempo",
        "asientos_disponibles": 28,
        "precio_base": 55000,
    },
    "LR404": {
        "origen": "Córdoba (COR)",
        "destino": "Buenos Aires (EZE)",
        "salida": "07:00",
        "llegada": "08:15",
        "fecha": "2026-07-17",
        "estado": "Cancelado",
        "asientos_disponibles": 0,
        "precio_base": 38000,
    },
}

POLITICAS_EQUIPAJE = {
    "económica": {
        "equipaje_mano": "1 bulto hasta 10kg (55x40x25cm)",
        "equipaje_bodega": "No incluido. Primer bolso: $8.000. Segundo bolso: $14.000.",
        "exceso_peso": "$1.500 por kg adicional",
        "objetos_especiales": "Bicicletas, tablas de surf: $12.000. Reservar con 48hs de anticipación.",
    },
    "ejecutiva": {
        "equipaje_mano": "2 bultos hasta 8kg cada uno",
        "equipaje_bodega": "2 bolsos incluidos hasta 23kg cada uno",
        "exceso_peso": "$1.000 por kg adicional",
        "objetos_especiales": "Bicicletas, tablas de surf: $8.000. Reservar con 24hs de anticipación.",
    },
}

RECLAMOS = []  # almacenamiento en memoria para la sesión


#  Implementación de las herramientas 

def consultar_vuelo(numero_vuelo: str) -> str:
    """Devuelve información de un vuelo por su número."""
    vuelo = VUELOS.get(numero_vuelo.upper())
    if not vuelo:
        return json.dumps({
            "error": f"No se encontró el vuelo {numero_vuelo}. Verificá el número e intentá de nuevo."
        }, ensure_ascii=False)
    return json.dumps({
        "vuelo": numero_vuelo.upper(),
        **vuelo
    }, ensure_ascii=False)


def consultar_politica_equipaje(clase: str) -> str:
    """Devuelve la política de equipaje según la clase del pasaje."""
    clase = clase.lower().strip()
    politica = POLITICAS_EQUIPAJE.get(clase)
    if not politica:
        return json.dumps({
            "error": f"Clase '{clase}' no reconocida. Las clases disponibles son: económica, ejecutiva."
        }, ensure_ascii=False)
    return json.dumps({
        "clase": clase,
        "politica": politica
    }, ensure_ascii=False)


def calcular_cambio_vuelo(numero_vuelo: str, nueva_fecha: str) -> str:
    """Calcula el costo de cambiar un vuelo a una nueva fecha."""
    vuelo = VUELOS.get(numero_vuelo.upper())
    if not vuelo:
        return json.dumps({
            "error": f"No se encontró el vuelo {numero_vuelo}."
        }, ensure_ascii=False)

    # Lógica ficticia: cargo fijo + 15% del precio base
    cargo_fijo = 5000
    cargo_porcentaje = int(vuelo["precio_base"] * 0.15)
    costo_total = cargo_fijo + cargo_porcentaje

    return json.dumps({
        "vuelo_original": numero_vuelo.upper(),
        "fecha_original": vuelo["fecha"],
        "nueva_fecha_solicitada": nueva_fecha,
        "cargo_fijo": f"${cargo_fijo:,}",
        "cargo_porcentaje": f"${cargo_porcentaje:,} (15% del precio base)",
        "costo_total_cambio": f"${costo_total:,}",
        "nota": "El cambio se puede realizar hasta 2 horas antes del vuelo original."
    }, ensure_ascii=False)


def registrar_reclamo(tipo: str, descripcion: str, numero_vuelo: str = None) -> str:
    """Registra un reclamo del pasajero y devuelve un número de caso."""
    numero_caso = f"REC-{len(RECLAMOS) + 1001}"
    reclamo = {
        "numero_caso": numero_caso,
        "tipo": tipo,
        "descripcion": descripcion,
        "vuelo": numero_vuelo or "No especificado",
        "fecha_registro": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "estado": "Recibido — En revisión",
        "tiempo_respuesta_estimado": "48 horas hábiles",
    }
    RECLAMOS.append(reclamo)
    return json.dumps(reclamo, ensure_ascii=False)


# ── Schemas para OpenAI function calling ───────────────────────────────────

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "consultar_vuelo",
            "description": "Consulta información de un vuelo de AeroLR: estado, horarios, origen, destino y asientos disponibles.",
            "parameters": {
                "type": "object",
                "properties": {
                    "numero_vuelo": {
                        "type": "string",
                        "description": "Número de vuelo, ej: LR101, LR202",
                    }
                },
                "required": ["numero_vuelo"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_politica_equipaje",
            "description": "Consulta las políticas de equipaje de AeroLR según la clase del pasaje (económica o ejecutiva).",
            "parameters": {
                "type": "object",
                "properties": {
                    "clase": {
                        "type": "string",
                        "description": "Clase del pasaje: 'económica' o 'ejecutiva'",
                        "enum": ["económica", "ejecutiva"],
                    }
                },
                "required": ["clase"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_cambio_vuelo",
            "description": "Calcula el costo de cambiar un vuelo a una nueva fecha.",
            "parameters": {
                "type": "object",
                "properties": {
                    "numero_vuelo": {
                        "type": "string",
                        "description": "Número de vuelo a cambiar, ej: LR101",
                    },
                    "nueva_fecha": {
                        "type": "string",
                        "description": "Nueva fecha deseada en formato YYYY-MM-DD",
                    },
                },
                "required": ["numero_vuelo", "nueva_fecha"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "registrar_reclamo",
            "description": "Registra un reclamo o queja del pasajero y genera un número de caso.",
            "parameters": {
                "type": "object",
                "properties": {
                    "tipo": {
                        "type": "string",
                        "description": "Tipo de reclamo",
                        "enum": ["equipaje perdido", "vuelo cancelado", "demora", "atención al cliente", "reembolso", "otro"],
                    },
                    "descripcion": {
                        "type": "string",
                        "description": "Descripción detallada del reclamo",
                    },
                    "numero_vuelo": {
                        "type": "string",
                        "description": "Número de vuelo relacionado (opcional)",
                    },
                },
                "required": ["tipo", "descripcion"],
            },
        },
    },
]

# Mapa de nombre → función ejecutable
TOOLS_MAP = {
    "consultar_vuelo": consultar_vuelo,
    "consultar_politica_equipaje": consultar_politica_equipaje,
    "calcular_cambio_vuelo": calcular_cambio_vuelo,
    "registrar_reclamo": registrar_reclamo,
}
