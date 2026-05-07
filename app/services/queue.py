import json
from redis import Redis
from app.core.config import settings

QUEUE_NAME = "glasses_events"

redis_client = Redis(
    host=settings.redis_host,
    port=settings.redis_port,
    db=settings.redis_db,
    decode_responses=True,
)


def enqueue_event(event_id: int) -> None:
    redis_client.lpush(QUEUE_NAME, json.dumps({"event_id": event_id}))


def dequeue_event(timeout: int = 5) -> int | None:
    item = redis_client.brpop(QUEUE_NAME, timeout=timeout)
    if item is None:
        return None
    _, raw = item
    return int(json.loads(raw)["event_id"])
