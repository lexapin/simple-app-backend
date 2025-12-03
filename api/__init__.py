from logging.config import dictConfig

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from lib.search import find_fastapi_routes
from config import get_config, set_config


config = get_config()


def create_app():
    app = FastAPI(title="API")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    set_config(app, config)

    routes = find_fastapi_routes("api")
    for route in routes:
        app.include_router(route, **route.RouterIncludingParams)

    dictConfig(app.config.logging.dict())

    return app
