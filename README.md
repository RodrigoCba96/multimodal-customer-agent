# Multimodal Customer Agent — AeroLR

A customer support agent for the fictional airline **AeroLR**, built with OpenAI GPT-4o-mini and function calling. It implements an autonomous agent loop with multiple chained tools and an interactive console interface.

---

## Architecture

```
User (text)
      ↓
 [app.py - Interactive Console]
      ↓
 [agent.py - Agent Loop]
      ↓
 OpenAI GPT-4o-mini + Function Calling
      ↓
 [tools.py]
   get_flight_status()
   get_baggage_policy()
   calculate_flight_change()
   register_complaint()
      ↓
 Final response to the user
```

## Technology Stack

| Component | Technology |
|---|---|
| LLM | OpenAI GPT-4o-mini |
| Function Calling | OpenAI Tools API |
| Interface | Interactive Console (Python) |
| Language | Python 3.10+ |

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/RodrigoCba96/multimodal-customer-agent.git
cd multimodal-customer-agent
```

### 2. Configure environment variables

```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 3. Install dependencies

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Linux/Mac:
source venv/bin/activate

pip install -r requirements.txt
```

### 4. Start the agent

```bash
cd src
python app.py
```

---

## Example Queries

| Query | Tool Invoked |
|---|---|
| What is the status of flight LR101? | `get_flight_status` |
| What baggage can I bring in Economy Class? | `get_baggage_policy` |
| How much does it cost to change flight LR202 to 2026-08-01? | `calculate_flight_change` |
| I want to file a complaint about lost baggage | `register_complaint` |

---

## Agent Tools

**`get_flight_status(flight_number)`**  
Returns the flight status, schedule, origin, destination, and available seats.  
Available flights: LR101, LR202, LR303, LR404.

**`get_baggage_policy(class_type)`**  
Returns carry-on, checked baggage, and special item policies for each travel class (Economy / Business).

**`calculate_flight_change(flight_number, new_date)`**  
Calculates the cost of changing a flight: fixed fee + 15% of the base fare.

**`register_complaint(type, description, flight_number?)`**  
Registers a complaint and returns a case number (e.g., REC-1001).

---

## Project Structure

```
multimodal-customer-agent/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
└── src/
    ├── tools.py     # AeroLR tools and mock data
    ├── agent.py     # Agent loop with function calling
    └── app.py       # Interactive console interface
```

---

## Author

**Rodrigo Córdoba** — AI Engineer & Full Stack Developer

- LinkedIn: https://www.linkedin.com/in/rodrigocordoba2296/
- GitHub: https://github.com/RodrigoCba96
