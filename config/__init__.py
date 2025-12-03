import logging

from functools import lru_cache
from os import path, getcwd
from pydantic_settings import BaseSettings, SettingsConfigDict

from .methods import set_config
from .models import ConfigBase

omni_logger = logging.getLogger("microservice.api.settings")


class Config(BaseSettings):
    app_name: str = "microservice-api"
    app_mode: str | None = None
    default_etc_path: str = getcwd() + '/api/etc'
    working_path: str = path.join(getcwd(), 'etc')
    config: dict | ConfigBase = {}
    model_config = SettingsConfigDict()

    class Config:
        env_prefix = ""
        case_insensitive = True


@lru_cache()
def get_config() -> Config:
    return Config()


__all__ = ["set_config", "get_config"]