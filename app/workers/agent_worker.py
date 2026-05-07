import time
from sqlalchemy import select
from app.agents.orchestrator import AgentOrchestrator
from app.db.session import SessionLocal
from app.models.entities import GlassesEvent
from app.services.queue import dequeue_event


def run_worker() -> None:
    orchestrator = AgentOrchestrator()
    print("Agent worker started. Waiting for glasses events...")

    while True:
        event_id = dequeue_event(timeout=5)
        if event_id is None:
            continue

        db = SessionLocal()
        try:
            event = db.execute(
                select(GlassesEvent).where(GlassesEvent.id == event_id)
            ).scalar_one_or_none()

            if event is None:
                print(f"Event {event_id} not found")
                continue

            if event.status == "processed":
                print(f"Event {event_id} already processed")
                continue

            print(f"Processing glasses event {event_id}")
            orchestrator.run(db, event)
            print(f"Processed glasses event {event_id}")

        except Exception as exc:
            db.rollback()
            print(f"Failed to process event {event_id}: {exc}")
        finally:
            db.close()

        time.sleep(0.2)


if __name__ == "__main__":
    run_worker()
