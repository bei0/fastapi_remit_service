import os
from typing import Any

from pydantic import BaseModel
from remit_service.config import ImportConfig


class __EtOrderSetting(BaseModel):
    BASE_DIR: str = os.path.dirname(os.path.abspath(__file__))
    UPLOAD_DIR: str = os.path.join(BASE_DIR, "uploads")
    EXPORT_DIR: str = os.path.join(BASE_DIR, "exports")
    LOG_DIR: str = os.path.join(BASE_DIR, "logs")
    OSS_SAVE_PATH: str = "oss_storage"
    OSS_LOCAL_PATH: str = os.path.join(BASE_DIR, "oss_storage")


EtOrderSetting = __EtOrderSetting()
