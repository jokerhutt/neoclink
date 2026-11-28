

from datetime import datetime
from uuid import UUID
from pydantic import BaseModel


class UserJuul(BaseModel):
    user_id: UUID
    user_snowflake: int
    battery_level: int
    charging: bool
    last_hit: datetime
    created_at: datetime



