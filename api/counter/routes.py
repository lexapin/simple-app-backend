import logging
import uuid

from fastapi import Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated

from api.database import get_async_database_session
from config import get_config
from lib.rest.models import ExtendedAPIRouter

from .crud import get_or_create_browser
from .schemas import BrowserSchema


logger = logging.getLogger('microservice.api.browser')
conf = get_config().config
counter_router = ExtendedAPIRouter(
    tags=["counter"]
)


@counter_router.get(
    "/browser",
    description="Выводит число обращений браузера",
    response_model=BrowserSchema,
)
async def get_browser(
        browser_hash: uuid.UUID = Header(None),
        async_session: AsyncSession = Depends(get_async_database_session)
):
    """
    returns browser
    """
    return await get_or_create_browser(async_session, browser_hash)
