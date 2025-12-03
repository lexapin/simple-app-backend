import datetime
import uuid

from pydantic import BaseModel as BaseSchema


class BrowserSchema(BaseSchema):
    created_at: datetime.datetime
    updated_at: datetime.datetime
    hash: uuid.UUID
    count: int
