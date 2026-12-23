import asyncio
import json
import logging
import time
from typing import Any, Optional

import redis.asyncio as redis

logger = logging.getLogger(__name__)

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    db=0,
    password=None,
    decode_responses=True,
    encoding="utf-8",
    max_connections=20,
    socket_connect_timeout=5,
    socket_timeout=5,
    health_check_interval=30
)



