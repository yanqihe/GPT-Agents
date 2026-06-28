from fastapi import APIRouter
from models import TaskListResponse, Task


router = APIRouter()


@router.get("/api/v1/daily_tasks", response_model=TaskListResponse, summary="获取每日任务列表")
def get_daily_tasks() -> TaskListResponse:
    """
    获取每日任务列表接口
    :return: 包含每日任务列表的响应
    """
    # 模拟数据
    tasks = [
        Task(task_id=1, task_name="完成项目文档", description="撰写项目的详细文档"),
        Task(task_id=2, task_name="参加会议", description="部门周会")
    ]
    return TaskListResponse(code=200, message="获取成功", data=tasks)