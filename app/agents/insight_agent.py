from sqlalchemy.orm import Session
from app.models.entities import AgentLog, GlassesEvent


class InsightAgent:
    name = "InsightAgent"

    def handle(self, db: Session, event: GlassesEvent, memory_result: dict) -> dict:
        memory_type = memory_result.get("memory_type", "note")

        suggested_action = "Save to memory"
        if memory_type == "idea":
            suggested_action = "Save as product insight"
        elif memory_type == "task":
            suggested_action = "Create follow-up task"
        elif memory_type == "message":
            suggested_action = "Review as incoming communication"

        result = {
            "suggested_action": suggested_action,
            "confidence": 0.71,
            "note": "Demo heuristic only. Replace with private production logic in a commercial system.",
        }
        db.add(AgentLog(event_id=event.id, agent_name=self.name, action="derive_insight", result=result))
        return result
