from pydantic import BaseModel
from typing import Optional


class SneakerBase(BaseModel):
    name: str
    colorway: str
    price: float
    size: float


class SneakerCreate(SneakerBase):
    pass
    # Challenge 2: Add brand_id: int here


class SneakerUpdate(BaseModel):
    name: Optional[str] = None
    colorway: Optional[str] = None
    price: Optional[float] = None
    size: Optional[float] = None


class SneakerResponse(SneakerBase):
    id: int

    model_config = {"from_attributes": True}
