from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.api import router
from models import TaskListResponse
from typing import Any


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request, exc) -> TaskListResponse:
    return TaskListResponse(code=500, message="服务内部异常", data=[])


app.include_router(router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)