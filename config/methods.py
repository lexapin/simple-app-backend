import os
import yaml

from .models import ConfigBase


def set_config(application, settings):
    default_config = read_config(settings.default_etc_path)
    settings_file = os.getenv("CONFIG_NAME", "config.yml")
    working_config = read_config(settings.working_path, config_file_name=settings_file)
    default_config.update(working_config)
    if application is not None:
        application.config = default_config
    settings.config = default_config


def read_config(config_path, config_file_name=None):
    if config_file_name is None:
        config_file_name = 'config.yml'
    config_file_path = os.path.join(config_path, config_file_name)
    root_config = read_config_from_file(config_file_path)
    print("=>", config_path, config_file_name)
    for sub_config_name in root_config.get("base", []):
        sub_config_file_path = os.path.join(config_path, sub_config_name)
        sub_config = read_config_from_file(sub_config_file_path)
        root_config.update(sub_config)
    return ConfigBase(root_config)


def read_config_from_file(config_file_path):
    if not os.path.isfile(config_file_path):
        return {}
    with open(config_file_path) as file:
        config = yaml.load(file, Loader=yaml.FullLoader) or {}
    return config
