import os
from remit_service.config import ImportConfig


class __Setting:
    PROJECT_DIR: str = os.path.dirname(__file__)
    RESOURCES_DIR: str = PROJECT_DIR


Setting = __Setting()

