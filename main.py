from fastapi import FastAPI
from pydantic import BaseModel
from router import AgentRouter
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
router = AgentRouter()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class AgentRequest(BaseModel):
    domain: str
    message: str

@app.post("/agent")
def run_agent(req: AgentRequest):
    response = router.run_agent(req.domain, req.message)
    return {"response": response}

@app.get("/")
def root():
    return {"message": "Backend is running!"}