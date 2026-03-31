from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .bitrix24_client import Bitrix24Client
from .config import get_settings

app = FastAPI(title="Tasker API", description="Bitrix24 Task Management API")


def get_client() -> Bitrix24Client:
    settings = get_settings()
    if not settings.is_configured:
        raise HTTPException(500, "Configuration is missing. Check .env file.")
    return Bitrix24Client(settings)


class StageResponse(BaseModel):
    ID: str
    TITLE: str


class TaskResponse(BaseModel):
    id: str
    title: str
    tags: list[str] = []


class StageTasksResponse(BaseModel):
    stage_id: str
    stage_title: str
    tasks: list[TaskResponse]
    count: int


@app.get("/stages", response_model=list[StageResponse])
async def get_stages():
    client = get_client()
    stages = client.get_stages()
    return [
        StageResponse(ID=str(s.get("ID", "")), TITLE=str(s.get("TITLE", "")))
        for s in stages.values()
    ]


@app.get("/stages/{stage_id}/tasks", response_model=StageTasksResponse)
async def get_stage_tasks(stage_id: str, use_or_filter: bool = False):
    client = get_client()
    stages = client.get_stages()

    stage_title = "Unknown"
    for s in stages.values():
        if str(s.get("ID", "")) == stage_id:
            stage_title = str(s.get("TITLE", ""))
            break

    tasks = client.get_tasks(stage_id, use_or_filter)

    task_responses = []
    for task in tasks:
        task_id = task.get("id", "")
        tags = client.get_task_tags(task_id)
        task_responses.append(
            TaskResponse(id=task_id, title=task.get("title", ""), tags=tags)
        )

    return StageTasksResponse(
        stage_id=stage_id,
        stage_title=stage_title,
        tasks=task_responses,
        count=len(task_responses),
    )


@app.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_task(task_id: str):
    client = get_client()
    task = client.get_task(task_id)
    if not task:
        raise HTTPException(404, "Task not found")

    tags = client.get_task_tags(task_id)
    return TaskResponse(id=task_id, title=task.get("title", ""), tags=tags)


@app.get("/health")
async def health_check():
    settings = get_settings()
    return {"status": "healthy", "configured": settings.is_configured}
