import logging
from typing import Optional
logger = logging.getLogger(__name__)


class AppError(Exception):
    status_code = 500

    def __init__(self, msg: str, *, log: bool = True):
        self.msg = msg
        super().__init__(msg)

        if log:
            logger.warning("%s: %s", self.__class__.__name__, msg)


class NotFound(AppError):
    status_code = 404

class BadRequest(AppError):
    status_code = 400

class Busy(AppError):
    status_code = 429

class PwdError(AppError):
    status_code = 401

class OpError(AppError):
    status_code = 403

class Conflict(AppError):
    status_code = 409


def info(
    msg:str = "成功",
    code:int = 200,
    data:Optional[dict] = None
):
    return {
        "msg":msg,
        "code":code,
        "data":data
    }