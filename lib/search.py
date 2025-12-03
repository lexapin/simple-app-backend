import os
import pkgutil

from contextlib import contextmanager

from .rest.models import ExtendedAPIRouter


@contextmanager
def working_directory_is_path(path: str):
    system_current_work_directory = os.getcwd()
    if path in os.getcwd().split("/"):
        sys_directory_array = system_current_work_directory.split("/")
        path_position = sys_directory_array.index(path)
        new_work_directory = "/".join(sys_directory_array[:path_position])
        os.chdir(new_work_directory)
        if path in os.getcwd().split("/"):
            raise NotADirectoryError(f"Cant recognize current directory "
                                     f"{system_current_work_directory} with path {path}")
    yield None
    os.chdir(system_current_work_directory)


def find_fastapi_routes(path: str | None = None):
    object_package_name = 'routes'
    compare_statement = lambda module, attr: isinstance(module.__dict__[attr], ExtendedAPIRouter)
    with working_directory_is_path(path):
        routes_list = find_objects_in_project(object_package_name, compare_statement, path)
    return routes_list


def find_objects_in_project(object_package_name, compare_statement, path: str | None = None):
    if path is None: path = ''
    main_package = path
    available_object_list = []
    for importer, package_name, _ in pkgutil.iter_modules([main_package]):
        full_package_name = '%s.%s' % (main_package, package_name)
        for sub_importer, sub_package_name, sub_ in pkgutil.iter_modules([f'{main_package}/{package_name}']):
            if sub_package_name == object_package_name:
                module = __import__(f'{full_package_name}.{sub_package_name}', fromlist=[''])
                for attr in dir(module):
                    if compare_statement(module, attr):
                        available_object_list.append(module.__dict__[attr])
    return available_object_list
