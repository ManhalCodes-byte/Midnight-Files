
from fastapi import FastAPI
from pydantic import BaseModel, Field

from backend import nova_memory
from backend import nova_intelligence


# ==================================================
# FASTAPI INITIALIZATION
# ==================================================

app = FastAPI(
    title="NOVA AI Backend",
    description="Offline-first AI assistant for Midnight Files",
    version="3.0.0"
)


# ==================================================
# REQUEST AND RESPONSE MODELS
# ==================================================

class NovaRequest(BaseModel):
    player_message: str
    case_id: str = "CASE_01"
    evidence_collected: list[str] = Field(default_factory=list)
    analysis_completed: list[str] = Field(default_factory=list)


class NovaResponse(BaseModel):
    assistant_name: str
    response: str
    case_id: str
    status: str


# ==================================================
# HOME ENDPOINT
# ==================================================

@app.get("/")
def home():
    return {
        "assistant": "NOVA",
        "project": "MIDNIGHT FILES",
        "status": "ONLINE",
        "intelligence": "LOCAL",
        "message": "NOVA is ready."
    }


# ==================================================
# HEALTH CHECK
# ==================================================

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "assistant": "NOVA",
        "backend": "FastAPI",
        "memory": "SQLite connected",
        "intelligence": "Local intelligence engine active"
    }


# ==================================================
# NOVA CHAT
# ==================================================

@app.post("/nova/chat", response_model=NovaResponse)
def nova_chat(request: NovaRequest):

    # Generate an intelligent, context-aware response
    response_text = nova_intelligence.generate_nova_response(
        player_message=request.player_message,
        case_id=request.case_id,
        evidence_collected=request.evidence_collected,
        analysis_completed=request.analysis_completed
    )

    # Save investigation progress
    nova_memory.save_case_progress(
        case_id=request.case_id,
        evidence_collected=request.evidence_collected,
        analysis_completed=request.analysis_completed
    )

    # Save conversation
    nova_memory.save_conversation(
        case_id=request.case_id,
        player_message=request.player_message,
        nova_response=response_text
    )

    return NovaResponse(
        assistant_name="NOVA",
        response=response_text,
        case_id=request.case_id,
        status="success"
    )


# ==================================================
# INVESTIGATION STATUS
# ==================================================

@app.get("/nova/status/{case_id}")
def get_nova_status(case_id: str):

    progress = nova_memory.load_case_progress(case_id)

    return nova_intelligence.get_investigation_status(
        evidence=progress["evidence_collected"],
        analyses=progress["analysis_completed"]
    )


# ==================================================
# RETRIEVE NOVA MEMORY
# ==================================================

@app.get("/nova/memory/{case_id}")
def get_nova_memory(case_id: str):

    progress = nova_memory.load_case_progress(case_id)

    conversations = nova_memory.get_recent_conversations(
        case_id=case_id,
        limit=10
    )

    return {
        "assistant": "NOVA",
        "case_id": case_id,
        "saved_progress": progress,
        "recent_conversations": conversations,
        "memory_status": "available"
    }
