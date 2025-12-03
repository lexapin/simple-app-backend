from logging.config import dictConfig

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.database import db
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

    db.make_connection(
        database_url=app.config.database.sqlalchemy_database_url,
        autocommit=app.config.database.autocommit,
    )

    routes = find_fastapi_routes("api")
    for route in routes:
        app.include_router(route, **route.RouterIncludingParams)

    dictConfig(app.config.logging.dict())

    return app
