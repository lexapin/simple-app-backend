import pytest

from .crud import get_or_create_browser


@pytest.mark.anyio
async def test_crud(async_database_session):
    browser_1 = await get_or_create_browser(async_database_session)
    assert browser_1.count == 1
    browser_2 = await get_or_create_browser(async_database_session, browser_1.hash)
    assert browser_1 == browser_2
    assert browser_1.count == 2


@pytest.mark.anyio
async def test_routes(fastapi_client):
    response = await fastapi_client.post(
        "/api/browser",
    )
    assert response.status_code == 200
    browser = response.json()
    assert browser['count'] == 1

    headers = {
        "Browser-Hash": browser['hash']
    }

    response = await fastapi_client.post(
        "/api/browser",
        headers=headers,
    )
    assert response.status_code == 200
    browser = response.json()
    assert browser['count'] == 2
