from .utils import AsyncApplicationSession


db = AsyncApplicationSession()


async def get_async_database_session():
    async with db.async_session_maker() as session:
        try:
            yield session
            await session.commit()
        finally:
            await session.close()
