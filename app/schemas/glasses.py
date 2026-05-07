from pydantic import BaseModel, Field


class GlassesEventCreate(BaseModel):
    device_id: str = Field(..., examples=["glasses-demo-001"])
    event_type: str = Field(..., examples=["voice_note"])
    transcript: str = Field(
        ...,
        examples=[
            "Remember this idea. Smart glasses are not the product. The backend memory layer is the product."
        ],
    )
    context: dict | None = Field(
        default=None,
        examples=[{"source": "demo", "location_label": "office", "confidence": 0.92}],
    )


class GlassesEventOut(BaseModel):
    id: int
    device_id: str
    event_type: str
    transcript: str
    context: dict | None
    status: str

    model_config = {"from_attributes": True}
