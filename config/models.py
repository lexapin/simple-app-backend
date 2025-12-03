from typing import Any, TypeVar


_T = TypeVar("_T")


class ConfigBase:
    def __init__(self, config: dict[str, Any], parse_lists: bool = True):
        self.__config = {}
        for key, value in config.items():
            if isinstance(value, dict):
                value = ConfigBase(value)
            elif isinstance(value, list) and parse_lists:
                value = self.__parse_list(value)
            self.__config[key] = value

    def __parse_list(self, list_value):
        result = []
        for v in list_value:
            if isinstance(v, dict):
                result.append(ConfigBase(v))
            elif isinstance(v, list):
                result.append(self.__parse_list(v))
            else:
                result.append(v)
        return result

    def __getattr__(self, item):
        return self.__config.get(item, None)

    def __setattr__(self, item: str, value: Any):
        if item.endswith('__config'):
            super(ConfigBase, self).__setattr__(item, value)
        else:
            self.__config[item] = value

    def __is_complex__(self, item: str):
        keys = item.split(".")
        if item not in self.keys():
            raise AttributeError(f"Item {item} not in object")
        return len(keys) > 1

    @staticmethod
    def __safe__(item: str):
        if item.startswith("[") and item.endswith("]"):
            return int(item[1:-1])
        return item

    def __getitem__(self, item: str):
        if self.__is_complex__(item):
            items = item.split(".")
            value = self
            for item in items:
                value = value[self.__safe__(item)]
            return value
        return self.__getattr__(item)

    def __setitem__(self, item: str, new_value: Any):
        if self.__is_complex__(item):
            items = item.split(".")
            value = self
            for item in items[:-1]:
                value = value[self.__safe__(item)]
            value[self.__safe__(items[-1])] = new_value
        else:
            self.__setattr__(item, new_value)

    def keys(self):
        keys = []
        for key, value in self.__config.items():
            keys.append(key)
            if isinstance(value, ConfigBase):
                sub_keys = value.keys()
            elif isinstance(value, list):
                sub_keys = self.iterable_keys(value)
            else:
                sub_keys = []
            for sub_key in sub_keys:
                keys.append(f"{key}.{sub_key}")
        return keys

    def iterable_keys(self, list_values: list):
        keys = []
        for i, v in enumerate(list_values):
            keys.append(f"[{i}]")
            if isinstance(v, ConfigBase):
                sub_keys = v.keys()
            elif isinstance(v, list):
                sub_keys = self.iterable_keys(v)
            else:
                sub_keys = []
            for sub_key in sub_keys:
                keys.append(f"[{i}].{sub_key}")
        return keys

    def dict(self):
        config = {}
        for item, value in self.__config.items():
            if isinstance(value, ConfigBase):
                value = value.dict()
            elif isinstance(value, list):
                value = self.__dump_list(value)
            config[item] = value
        return config

    def update(self, new_config: _T):
        current_keys = self.keys()
        for key in new_config.keys():
            if isinstance(new_config[key], ConfigBase):
                continue
            if isinstance(new_config[key], list) and any([isinstance(v, ConfigBase) for v in new_config[key]]):
                continue
            if key in current_keys:
                self[key] = new_config[key]

    def __dump_list(self, list_value):
        list_config = []
        for value in list_value:
            if isinstance(value, ConfigBase):
                list_config.append(value.dict())
            elif isinstance(value, list):
                list_config.append(self.__dump_list(value))
            else:
                list_config.append(value)
        return list_config

    def __repr__(self):
        return f"Config({self.dict()})"
