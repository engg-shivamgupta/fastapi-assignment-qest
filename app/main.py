from fastapi import FastAPI, HTTPException
from app.agents.support_agent import handle_support_query
from app.agents.dashboard_agent import handle_dashboard_query
from pydantic import BaseModel

app = FastAPI(
    title="Multi-Agent Service Platform",
    description="Backend for support and dashboard agents",
    version="1.0.0"
)

class QueryRequest(BaseModel):
    query: str

@app.post("/support-agent")
async def support_agent_endpoint(request: QueryRequest):
    try:
        response = handle_support_query(request.query)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/dashboard-agent")
async def dashboard_agent_endpoint(request: QueryRequest):
    try:
        response = handle_dashboard_query(request.query)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.on_event("shutdown")
def shutdown_event():
    from app.database.connection import MongoDBConnection
    MongoDBConnection.close_connection()