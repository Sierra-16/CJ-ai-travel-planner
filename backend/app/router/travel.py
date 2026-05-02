from fastapi import APIRouter

from celery.result import AsyncResult

# 使用相对模块导入，确保在以 app 目录为工作目录运行时可被找到
from plan_result_schema import GenerateRequest
from services.travel_generator import generate_travel_plan
from services.travel_tasks import generate_travel_plan_task
from core.celery_app import celery_app

router = APIRouter(prefix="/api/travel", tags=["travel"])


# @router.post("/generate")
# async def generate_plan(req: GenerateRequest):
#     """接收 GenerateRequest,调用生成器并返回结果"""
#     resp = await generate_travel_plan(req)
#     return resp


@router.post("/generate")
async def generate_plan_async(req: GenerateRequest):
    """提交旅行计划生成任务到 Celery，立即返回 task_id。"""
    task = generate_travel_plan_task.delay(req.model_dump(mode="json"))
    return {"task_id": task.id, "status": task.status}


@router.get("/tasks/{task_id}")
async def get_generate_task(task_id: str):
    """查询 Celery 任务状态和结果。"""
    result = AsyncResult(task_id, app=celery_app)
    response = {"task_id": task_id, "status": result.status}
    if result.successful():
        response["result"] = result.result
    elif result.failed():
        response["error"] = str(result.result)
    elif result.state == "PENDING" and not result.ready():
        response["detail"] = "任务尚未开始执行或 task_id 无效"
    return response