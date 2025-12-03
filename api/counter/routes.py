import logging

from fastapi import Request, Depends
# from fastapi_permissions import Allow
# from sqlalchemy.ext.asyncio import AsyncSession

from lib.rest.models import ExtendedAPIRouter
# from api.lib.database import get_async_database_session

from config import get_config

logger = logging.getLogger('microservice.api.example')
conf = get_config().config
counter_router = ExtendedAPIRouter(
    tags=["counter"]
)


@counter_router.get(
    "/config",
    description="Пример АПИ",
)
async def config(
        request: Request,
        name: str | None = None
):
    """
    example
    """
    return conf.dict()
