from sqlalchemy.orm import Session
from app.models.entities import AgentLog, GlassesEvent


class NotificationAgent:
    name = "NotificationAgent"

    def handle(self, db: Session, event: GlassesEvent, memory_result: dict, insight_result: dict) -> dict:
        summary = memory_result.get("summary", "")
        preview = summary if len(summary) <= 96 else summary[:93].rstrip() + "..."
        notification = f"Captured {memory_result.get('memory_type', 'memory')}: {preview}"

        result = {
            "target": "simulated_glasses_overlay",
            "notification_preview": notification,
            "delivery_status": "simulated",
            "suggested_action": insight_result.get("suggested_action"),
        }
        db.add(AgentLog(event_id=event.id, agent_name=self.name, action="simulate_notification", result=result))
        return result
