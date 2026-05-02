import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from router import attraction
from router import travel

logger = logging.getLogger(__name__)

app = FastAPI(title="Travel Agent API", version="0.1.0")



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #允许的源
    allow_methods=["*"], #允许的HTTP方法
    allow_headers=["*"], #允许的HTTP头
    allow_credentials=True, #是否允许携带cookie
)


@app.get("/")
def root():
    return {
        "message": "Travel Agent API is running",
    }
@app.get("/api/v1/health")
def health_check():
    return {
        "status": "ok",
    }

app.include_router(travel.router)
app.include_router(attraction.router)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "请求参数校验失败",
            "detail": exc.errors(),
        },
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.detail,
        },
    )


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled exception while processing request")
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "服务器内部错误",
        },
    )




if __name__ == "__main__":
    import uvicorn

    # 直接运行这个脚本会启动 FastAPI 服务，监听在 8000 端口。
    uvicorn.run(app, host="127.0.0.1", port=8000)