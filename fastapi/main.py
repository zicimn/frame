from fastapi import FastAPI,Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import contextlib
import uvicorn


from resp import info,AppError
from config import CORS_ORIGINS,async_engine,Base



@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        async with async_engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception as e:
        if "already exists" not in str(e):
            raise

app = FastAPI(lifespan=lifespan)

app.middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS, #对接端口
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(AppError)
async def handle_app_error(request: Request, exc: AppError) -> JSONResponse:
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.msg})

@app.get("/api/health")
async def health():
    return info(msg="服务正常",data={"status":"health"})

if __name__ == "__main__":
    uvicorn.run("main:app",reload=True,reload_excludes=["logs/*", "*.log", "__pycache__/*"],)
