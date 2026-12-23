import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv(override=True)


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"缺少必需的环境变量：{name}")
    return value


# MySQL（异步驱动 aiomysql）
ASYNC_DATABASE_URL = require_env("ASYNC_DATABASE_URL")

# SQL 日志默认关闭，排查问题时设置 DB_ECHO=true
DB_ECHO = os.getenv("DB_ECHO", "false").lower() in ("1", "true", "yes", "on")