from sqlalchemy.orm import Session
from app.agents.capture_agent import CaptureAgent
from app.agents.memory_agent import MemoryAgent
from app.agents.insight_agent import InsightAgent
from app.agents.notification_agent import NotificationAgent
from app.models.entities import GlassesEvent, StructuredMemory


class AgentOrchestrator:
    def __init__(self) -> None:
        self.capture_agent = CaptureAgent()
        self.memory_agent = MemoryAgent()
        self.insight_agent = InsightAgent()
        self.notification_agent = NotificationAgent()

    def run(self, db: Session, event: GlassesEvent) -> dict:
        capture_result = self.capture_agent.handle(db, event)
        memory_result = self.memory_agent.handle(db, event)
        insight_result = self.insight_agent.handle(db, event, memory_result)
        notification_result = self.notification_agent.handle(db, event, memory_result, insight_result)

        memory = StructuredMemory(
            event_id=event.id,
            memory_type=memory_result["memory_type"],
            summary=memory_result["summary"],
            tags={"items": memory_result["tags"]},
            suggested_action=insight_result["suggested_action"],
            notification_preview=notification_result["notification_preview"],
            payload={
                "capture": capture_result,
                "memory": memory_result,
                "insight": insight_result,
                "notification": notification_result,
            },
        )

        db.add(memory)
        event.status = "processed"
        db.commit()

        return memory.payload
