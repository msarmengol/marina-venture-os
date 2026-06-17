from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from dotenv import load_dotenv

from agents.chief_of_staff import ChiefOfStaffAgent
from tools.logger import log


load_dotenv()

app = FastAPI(
    title="Marina Venture OS API",
    version="4A.0"
)

agent = ChiefOfStaffAgent()


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    response: str


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "Marina Venture OS",
        "phase": "4A"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="El mensaje no puede estar vacío."
        )

    try:
        response = agent.respond(message)

    except Exception as error:
        log(f"API ERROR: {error}")
        raise HTTPException(
            status_code=500,
            detail="Error interno procesando la respuesta del agente."
        )

    if not response:
        raise HTTPException(
            status_code=500,
            detail="El agente devolvió una respuesta vacía."
        )

    return ChatResponse(response=response)