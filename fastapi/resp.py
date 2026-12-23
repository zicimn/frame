import logging
from typing import Any, Optional

from fastapi.responses import JSONResponse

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

class Conflict(AppError):
    status_code = 409

def info(
    msg : str = "返回信息",
    code: int = 200,
    data: Optional[Any] = None,
    total: Optional[int] = None,
    detail: Optional[Any] = None,
)->dict:
    return{
        "msg":msg,
        "code":code,
        "data":data,
        "total":total,
        "detail":detail,
    }


_ERROR_MSG_BY_STATUS: dict[int, str] = {
    400: "请求参数有误",
    401: "未认证或登录已过期",
    403: "没有访问权限",
    404: "请求的资源不存在或已停用",
    409: "请求的资源状态冲突",
    422: "请求参数校验失败",
    429: "请求过于频繁，请稍后再试",
    500: "服务器内部错误",
}


def fail_with(
    status_code: int,
    *,
    detail: Optional[Any] = None,
    msg: Optional[str] = None,
) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content=info(
            msg=msg or _ERROR_MSG_BY_STATUS.get(status_code, "请求处理失败"),
            code=status_code,
            data=None,
            detail=detail,
        ),
    )


def fail(e: AppError) -> JSONResponse:
    return fail_with(e.status_code, detail=e.msg)


    