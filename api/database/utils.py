import pkgutil

from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio import async_sessionmaker

from sqlalchemy.ext.declarative import DeclarativeMeta
from sqlalchemy.pool import NullPool


def discover_project_for_models(path=None):
    path = path or ''
    models_package_name = "models"
    main_package = path
    available_object_list = []
    # discovering modules in path
    for importer, package_name, _ in pkgutil.iter_modules([main_package]):
        full_package_name = '%s.%s' % (main_package, package_name)
        # find models sub_pacckages in modules
        for sub_importer, sub_package_name, sub_ in pkgutil.iter_modules([f'{main_package}/{package_name}']):
            if sub_package_name == models_package_name:
                module = __import__(f'{full_package_name}.{sub_package_name}', fromlist=[''])
                for attr in dir(module):
                    if isinstance(module.__dict__[attr], DeclarativeMeta):
                        available_object_list.append(module.__dict__[attr])
    return available_object_list


class AsyncApplicationSession:
    async_engine = None
    async_session_maker = None

    def __init__(self):
        pass

    def make_connection(self, database_url, autocommit):
        self.async_engine = create_async_engine(database_url, poolclass=NullPool, pool_reset_on_return=None)
        self.async_session_maker = async_sessionmaker(self.async_engine, expire_on_commit=False)


def database_url(driver, host, port, database, user, password, **kwargs):
    driver = f"{driver}://"
    login = f"{user}:{password}@"
    url = f"{host}:{port}/{database}"
    return driver + login + url
