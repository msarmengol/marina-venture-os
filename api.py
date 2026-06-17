from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv

from agents.chief_of_staff import ChiefOfStaffAgent


load_dotenv()

app = FastAPI(
    title="Marina Venture OS API",
    version="4A.0"
)

agent = ChiefOfStaffAgent()


class ChatRequest(BaseModel):
    message: str


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "Marina Venture OS",
        "phase": "4A"
    }


@app.post("/chat")
def chat(request: ChatRequest):
    response = agent.respond(request.message)

    return {
        "response": response
    }