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

# 允许的前端来源：前台 3000、管理端 3001
CORS_ORIGINS = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ORIGINS",
        "http://localhost:3000,http://localhost:3001,"
        "http://127.0.0.1:3000,http://127.0.0.1:3001",
    ).split(",")
    if origin.strip()
]

# SQL 日志默认关闭，排查问题时设置 DB_ECHO=true
DB_ECHO = os.getenv("DB_ECHO", "false").lower() in ("1", "true", "yes", "on")