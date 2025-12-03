import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import BrowserModel


async def create_browser(async_session: AsyncSession) -> BrowserModel:
    browser_model = BrowserModel()
    async_session.add(browser_model)
    return browser_model


async def get_or_create_browser(async_session: AsyncSession, browser_hash: uuid.UUID = None) -> BrowserModel:
    browser_model = None
    if browser_hash:
        query = select(BrowserModel).filter(BrowserModel.hash == browser_hash)
        result = await async_session.execute(query)
        browser_model = result.scalar_one_or_none()
    if not browser_model:
        browser_model = await create_browser(async_session)
        await async_session.commit()
    browser_model.count += 1
    await async_session.commit()
    return browser_model
