from sqlalchemy.orm import Session
from app.models.entities import AgentLog, GlassesEvent


class CaptureAgent:
    name = "CaptureAgent"

    def handle(self, db: Session, event: GlassesEvent) -> dict:
        result = {
            "accepted": bool(event.transcript.strip()),
            "event_type": event.event_type,
            "device_id": event.device_id,
            "input_chars": len(event.transcript),
            "source": (event.context or {}).get("source", "unknown"),
        }
        db.add(AgentLog(event_id=event.id, agent_name=self.name, action="capture_input", result=result))
        return result
