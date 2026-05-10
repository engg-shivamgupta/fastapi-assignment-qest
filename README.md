
# Multi-Agent Service Platform

A production-ready AI backend built with FastAPI that exposes two intelligent agents:

* **Support Agent** – Handles customer support and operational queries.
* **Dashboard Agent** – Generates business insights and dashboard-oriented responses.

The application integrates AI agent orchestration, MongoDB persistence, and modular architecture to demonstrate real-world backend engineering practices.

---

## Features

* FastAPI-based REST API
* Multi-agent architecture
* Dedicated Support and Dashboard AI agents
* CrewAI and LangChain integration
* MongoDB database connectivity
* Pydantic request validation
* Modular folder structure
* Automatic Swagger and ReDoc documentation
* Graceful database connection shutdown
* Environment-based configuration using `.env`

---

## Tech Stack

### Backend

* Python 3.10+
* FastAPI
* Uvicorn
* Pydantic

### AI Frameworks

* CrewAI
* LangChain

### Database

* MongoDB
* PyMongo

### Configuration

* Python-dotenv

---

## Project Structure

```text
fastapi-assignment-qest/
│
├── app/
│   ├── agents/
│   │   ├── support_agent.py       # Customer support agent logic
│   │   └── dashboard_agent.py     # Dashboard analytics agent logic
│   │
│   ├── database/
│   │   └── connection.py          # MongoDB connection manager
│   │
│   ├── models/                    # Data models and schemas
│   ├── tools/                     # Reusable tools for agents
│   ├── utils/                     # Utility/helper functions
│   │
│   ├── __init__.py
│   └── main.py                    # FastAPI entry point
│
├── .env                           # Environment variables
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Architecture Overview

### API Layer

`main.py` defines REST endpoints and validates input using Pydantic.

### Agent Layer

Each AI agent is encapsulated in its own module under `app/agents`.

### Database Layer

`MongoDBConnection` manages connection lifecycle.

### Tool Layer

Reusable utilities and custom tools that agents can invoke.

### Utility Layer

Shared helper functions and configuration logic.

---

## API Endpoints

| Method | Endpoint           | Description                                    |
| -----: | ------------------ | ---------------------------------------------- |
|   POST | `/support-agent`   | Submit a support query to the AI support agent |
|   POST | `/dashboard-agent` | Submit a business analytics query              |

---

## Request Schema

```json
{
  "query": "How many active users signed up this week?"
}
```

---

## Response Schema

```json
{
  "response": "There were 1,245 new users this week, a 12% increase over last week."
}
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/engg-shivamgupta/fastapi-assignment-qest.git
cd fastapi-assignment-qest
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/Mac

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=multi_agent_db
OPENAI_API_KEY=your_api_key_here
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

---

## API Documentation

* Swagger UI: `http://127.0.0.1:8000/docs`
* ReDoc: `http://127.0.0.1:8000/redoc`

---

## Example API Calls

### Support Agent

```bash
curl -X POST http://127.0.0.1:xxxx/support-agent \
-H "Content-Type: application/json" \
-d '{"query": "How can I reset my password?"}'
```

### Dashboard Agent

```bash
curl -X POST http://127.0.0.1:xxxx/dashboard-agent \
-H "Content-Type: application/json" \
-d '{"query": "Show revenue trend for last quarter"}'
```

---

## Main Application Flow

1. Client sends a POST request with a `query` field.
2. FastAPI validates the request.
3. Relevant agent processes the query.
4. Agent may use tools and MongoDB context.
5. Structured response is returned.
6. MongoDB connection is closed during shutdown.

---

## Dependencies Used

From `requirements.txt`:

* fastapi
* uvicorn
* pymongo
* crewai
* langchain
* python-dotenv
* pydantic

---

## Error Handling

The application wraps agent execution in try/except blocks and returns:

```json
{
  "detail": "Error message"
}
```

with HTTP status code `500` when failures occur.

---

## Production Considerations

* Modular and scalable architecture
* Environment-based secrets
* Database connection lifecycle management
* Easily extendable with new agents
* Auto-generated API documentation

---

## Future Enhancements

* JWT authentication
* Conversation history storage
* Rate limiting
* Docker and Docker Compose
* CI/CD pipeline
* Unit and integration tests
* Observability and logging

---

## Key Learning Outcomes

This project demonstrates:

* Building AI-powered APIs with FastAPI
* Multi-agent orchestration using CrewAI
* Integrating LangChain tools and workflows
* MongoDB connection management
* Clean and modular backend architecture
* API validation and exception handling

---

## Author

**Shivam Gupta**

* GitHub: (https://github.com/engg-shivamgupta)

---

## License

This project is intended for educational and portfolio purposes.
