from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class TodoBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    priority: int = 0
    due_date: Optional[date] = None
    done: bool = False


class TodoCreate(TodoBase):
    pass


class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    priority: Optional[int] = None
    due_date: Optional[date] = None
    done: Optional[bool] = None


class TodoRead(TodoBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
