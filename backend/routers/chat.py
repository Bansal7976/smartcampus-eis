from fastapi import APIRouter
from pydantic import BaseModel
from agent.eis_agent import query

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    answer: str


@router.post("", response_model=ChatResponse)
async def chat(payload: ChatRequest):
    answer = await query(payload.question)
    return ChatResponse(answer=answer)
