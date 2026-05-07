# Architecture

This demo intentionally keeps the architecture simple.

## Components

### FastAPI API

Receives smart-glasses style events.

### MySQL

Stores:

- raw captured events
- structured memories
- agent logs

### Redis

Queues captured events for async processing.

### Agent worker

Runs the event through demo agents.

## Agents

### CaptureAgent

Validates and normalizes incoming captured input.

### MemoryAgent

Creates a simple structured memory object.

### InsightAgent

Adds a generic suggested action.

### NotificationAgent

Simulates a notification back to smart glasses or mobile UI.

## Production extension points

A real product could add:

- real STT
- real wearable SDK
- mobile push notifications
- authenticated users
- team spaces
- vector search
- approval workflows
- domain-specific workflows

Those are intentionally outside this public demo.
