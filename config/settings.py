import yaml
import os

CONFIG_PATH = os.path.join(
    os.path.dirname(__file__),
    "config.yaml"
)


def load_config():
    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


config = load_config()

ENVIRONMENT = os.getenv(
    "ENV",
    config["default_environment"]
).lower()

if ENVIRONMENT not in config["environments"]:
    raise ValueError(f"Invalid environment: {ENVIRONMENT}")

BASE_URL = config["environments"][ENVIRONMENT]["base_url"]

REQUEST_TIMEOUT = config.get("request_timeout", 30)

USERNAME = os.getenv(
    "API_USERNAME",
    config["credentials"]["username"]
)

PASSWORD = os.getenv(
    "API_PASSWORD",
    config["credentials"]["password"]
)