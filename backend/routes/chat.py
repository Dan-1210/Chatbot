
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.services.conversation_service import conversation_service


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class ChatMessage(BaseModel):
    session_id: str = Field(min_length=1)
    message: str = Field(min_length=1, max_length=10000)


@router.post("/start")
def start_chat():
    return conversation_service.start_conversation()


@router.get("/history")
def get_chat_history():
    try:
        return conversation_service.get_all_conversations()
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve conversation history."
        )


@router.get("/history/{session_id}")
def get_conversation_history(session_id: str):
    try:
        messages = conversation_service.get_conversation_messages(
            session_id
        )
        return {
            "session_id": session_id,
            "messages": messages
        }
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve conversation messages."
        )


@router.post("/message")
def send_chat_message(request: ChatMessage):
    try:
        return conversation_service.send_message(
            session_id=request.session_id,
            message=request.message
        )
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the response."
        )


@router.post("/regenerate/{session_id}")
def regenerate_chat_response(session_id: str):
    try:
        return conversation_service.regenerate_response(session_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to regenerate the response."
        )


@router.delete("/history/empty")
def delete_empty_conversations():
    try:
        return conversation_service.delete_empty_conversations()
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to delete empty conversations."
        )


@router.delete("/history/{session_id}")
def delete_conversation(session_id: str):
    try:
        return conversation_service.delete_conversation(session_id)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to delete conversation."
        )
