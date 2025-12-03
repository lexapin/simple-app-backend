import datetime
import uuid

from sqlalchemy import event, types
from sqlalchemy.orm import Mapped, Mapper, mapped_column

from api.database.models import BaseModel


class BrowserModel(BaseModel):
    __tablename__ = 'browsers'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    hash: Mapped[uuid.UUID] = mapped_column(types.Uuid(as_uuid=True), unique=True, default=uuid.uuid4)
    count: Mapped[int] = mapped_column(server_default="0")


@event.listens_for(BrowserModel, 'before_update')
def receive_before_update(mapper: Mapper, connection, target: BrowserModel):
    target.updated_at = datetime.datetime.now()
