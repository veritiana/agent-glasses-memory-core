from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import AgentLog, GlassesEvent, StructuredMemory
from app.schemas.glasses import GlassesEventCreate, GlassesEventOut
from app.services.queue import enqueue_event

router = APIRouter(prefix="/api/v1")


@router.post("/glasses/events", response_model=GlassesEventOut)
def create_glasses_event(payload: GlassesEventCreate, db: Session = Depends(get_db)):
    event = GlassesEvent(
        device_id=payload.device_id,
        event_type=payload.event_type,
        transcript=payload.transcript,
        context=payload.context,
    )
    db.add(event)
    db.commit()
    db.refresh(event)

    enqueue_event(event.id)
    return event


@router.get("/glasses/events")
def list_glasses_events(db: Session = Depends(get_db)):
    rows = db.execute(select(GlassesEvent).order_by(GlassesEvent.id.desc()).limit(50)).scalars().all()
    return [
        {
            "id": row.id,
            "device_id": row.device_id,
            "event_type": row.event_type,
            "transcript": row.transcript,
            "context": row.context,
            "status": row.status,
            "created_at": row.created_at,
        }
        for row in rows
    ]


@router.get("/memories")
def list_memories(db: Session = Depends(get_db)):
    rows = db.execute(select(StructuredMemory).order_by(StructuredMemory.id.desc()).limit(50)).scalars().all()
    return [
        {
            "id": row.id,
            "event_id": row.event_id,
            "memory_type": row.memory_type,
            "summary": row.summary,
            "tags": row.tags,
            "suggested_action": row.suggested_action,
            "notification_preview": row.notification_preview,
            "created_at": row.created_at,
        }
        for row in rows
    ]


@router.get("/agent-logs")
def list_agent_logs(db: Session = Depends(get_db)):
    rows = db.execute(select(AgentLog).order_by(AgentLog.id.desc()).limit(100)).scalars().all()
    return [
        {
            "id": row.id,
            "event_id": row.event_id,
            "agent_name": row.agent_name,
            "action": row.action,
            "result": row.result,
            "created_at": row.created_at,
        }
        for row in rows
    ]
