from sqlalchemy.orm import Session
from app.models.entities import AgentLog, GlassesEvent


class MemoryAgent:
    name = "MemoryAgent"

    def handle(self, db: Session, event: GlassesEvent) -> dict:
        text = event.transcript.strip()
        lower = text.lower()

        memory_type = "note"
        if "idea" in lower or "remember" in lower:
            memory_type = "idea"
        elif "email" in lower or "message" in lower:
            memory_type = "message"
        elif "task" in lower or "follow up" in lower:
            memory_type = "task"

        summary = text
        if len(summary) > 180:
            summary = summary[:177].rstrip() + "..."

        tags = ["demo", "smart-glasses", "memory"]
        if memory_type not in tags:
            tags.append(memory_type)

        result = {
            "memory_type": memory_type,
            "summary": summary,
            "tags": tags,
        }
        db.add(AgentLog(event_id=event.id, agent_name=self.name, action="structure_memory", result=result))
        return result
