# Multimodal Customer Agent — AeroLR

Agente de atención al cliente para la aerolínea ficticia **AeroLR**, construido con OpenAI GPT-4o-mini y function calling. Implementa un loop de agente autónomo con múltiples herramientas encadenadas e interfaz de consola interactiva.

---

## Arquitectura

```
Usuario (texto)
      ↓
 [app.py - Consola interactiva]
      ↓
 [agent.py - Loop del agente]
      ↓
 OpenAI GPT-4o-mini + Function Calling
      ↓
 [tools.py]
   consultar_vuelo()
   consultar_politica_equipaje()
   calcular_cambio_vuelo()
   registrar_reclamo()
      ↓
 Respuesta final al usuario
```

## Stack

| Componente | Tecnología |
|---|---|
| LLM | OpenAI GPT-4o-mini |
| Function Calling | OpenAI Tools API |
| Interfaz | Consola interactiva (Python) |
| Lenguaje | Python 3.10+ |

---

## Instalación y uso

### 1. Clonar el repositorio

```bash
git clone https://github.com/RodrigoCba96/multimodal-customer-agent.git
cd multimodal-customer-agent
```

### 2. Configurar variables de entorno

```bash
cp .env.example .env
# Editá .env y agregá tu OPENAI_API_KEY
```

### 3. Instalar dependencias

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
```

### 4. Iniciar el agente

```bash
cd src
python app.py
```

---

## Ejemplos de consultas

| Consulta | Herramienta activada |
|---|---|
| Cual es el estado del vuelo LR101? | `consultar_vuelo` |
| Que equipaje puedo llevar en clase economica? | `consultar_politica_equipaje` |
| Cuanto cuesta cambiar el LR202 al 2026-08-01? | `calcular_cambio_vuelo` |
| Quiero hacer un reclamo por equipaje perdido | `registrar_reclamo` |

---

## Herramientas del agente

**`consultar_vuelo(numero_vuelo)`**
Devuelve estado, horarios, origen/destino y asientos disponibles.
Vuelos disponibles: LR101, LR202, LR303, LR404.

**`consultar_politica_equipaje(clase)`**
Devuelve políticas de equipaje de mano, bodega y objetos especiales por clase (económica / ejecutiva).

**`calcular_cambio_vuelo(numero_vuelo, nueva_fecha)`**
Calcula el costo de cambiar un vuelo: cargo fijo + 15% del precio base.

**`registrar_reclamo(tipo, descripcion, numero_vuelo?)`**
Registra el reclamo y devuelve un número de caso (ej: REC-1001).

---

## Estructura del proyecto

```
multimodal-customer-agent/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── src/
    ├── tools.py     # Herramientas y datos ficticios de AeroLR
    ├── agent.py     # Loop del agente con function calling
    └── app.py       # Interfaz de consola interactiva
```

---

## Autor

**Rodrigo Córdoba** — AI Engineer & Full Stack Developer
[LinkedIn](https://www.linkedin.com/in/rodrigocordoba2296/) · [GitHub](https://github.com/RodrigoCba96)