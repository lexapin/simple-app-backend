from fastapi import APIRouter


class ExtendedAPIRouter(APIRouter):
    def __init__(self, *args, **kwargs):
        if "prefix" in kwargs:
            self.__prefix = kwargs.pop("prefix")
        else:
            self.__prefix = "/api"
        if not self.__prefix.startswith("/"):
            self.__prefix = "/" + self.__prefix
        if "tags" in kwargs:
            self.__tags = kwargs.pop("tags")
        else:
            self.__tags = ["ungrouped",]
        if "responses" in kwargs:
            self.__responses = kwargs.pop("responses")
        else:
            self.__responses = {404: {"description": "Not found"}}
        if "dependencies" in kwargs:
            self.__dependencies = kwargs.pop("dependencies")
        else:
            self.__dependencies = [],
        super().__init__(*args, **kwargs)

    @property
    def RouterIncludingParams(self) -> dict:
        return dict(
            prefix=self.__prefix,
            tags=self.__tags,
            # dependencies=self.dependencies,
            responses=self.__responses,
        )
