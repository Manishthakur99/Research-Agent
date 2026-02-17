from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .agent import run_agent

app = FastAPI()

# CORS for frontend
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/query")
async def query_endpoint(data: dict):
    try:
        result = run_agent(data["query"], data.get("mode", "quick"))
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent error: {str(e)}")
