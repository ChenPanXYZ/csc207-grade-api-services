import importlib
import os
from ast import literal_eval


DEFAULT_APIS_WITHOUT_TOKENS = [
    "user_apis.signUp",
    "team_apis.get_all_teams",
    "user_apis.getAllData",
    "user_apis.create_user",
    "user_apis.change_password",
    "user_apis.checkIfUserExists",
    "user_apis.get_user",
]


def _env(name):
    value = os.environ.get(name)
    if value is None or value == "":
        return None
    return value


def _legacy_config_value(name, default=None):
    try:
        legacy_config = importlib.import_module("config")
    except ModuleNotFoundError:
        return default
    return getattr(legacy_config, name, default)


def _required_setting(name):
    value = _env(name) or _legacy_config_value(name)
    if value is None or value == "":
        raise RuntimeError(
            f"Missing required setting {name}. Set it in your host environment "
            "or define it in your local config.py."
        )
    return value


def _list_setting(name, default):
    value = _env(name)
    if value:
        try:
            parsed = literal_eval(value)
        except (SyntaxError, ValueError):
            parsed = None

        if isinstance(parsed, (list, tuple, set)):
            return [str(item).strip() for item in parsed if str(item).strip()]

        return [item.strip() for item in value.split(",") if item.strip()]

    legacy_value = _legacy_config_value(name)
    if legacy_value:
        return legacy_value

    return default


MONGO_DB_CONNECTION_STRING = _required_setting("MONGO_DB_CONNECTION_STRING")
MONGO_DB_NAME = _env("MONGO_DB_NAME") or _legacy_config_value(
    "MONGO_DB_NAME",
    "grade-apis-2026-summer",
)
SUPER_TOKEN = _required_setting("SUPER_TOKEN")
APIS_WITHOUT_TOKENS = _list_setting(
    "APIS_WITHOUT_TOKENS",
    DEFAULT_APIS_WITHOUT_TOKENS,
)
