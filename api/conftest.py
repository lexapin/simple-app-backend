import asyncio
import pytest
from httpx import AsyncClient, ASGITransport

from .database import db
from .database.models import BaseModel
from . import create_app


@pytest.fixture(scope="function", autouse=True)
async def fastapi_client():
    app = create_app()
    async with AsyncClient(
            transport=ASGITransport(app=app), base_url="http://test"
    ) as test_client:
        yield test_client


@pytest.fixture(scope="function", autouse=True)
async def async_database_session(fastapi_client):
    async with db.async_engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.drop_all)
        await conn.run_sync(BaseModel.metadata.create_all)

    try:
        async with db.async_session_maker() as async_session:
            yield async_session
    finally:
        pass


@pytest.yield_fixture(scope='session')
def event_loop():
    """Create an instance of the default event loop for each test case."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def anyio_backend():
    return 'asyncio'
