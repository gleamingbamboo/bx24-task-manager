import logging
from typing import Any

from bitrix24 import Bitrix24

from .config import Settings

logger = logging.getLogger(__name__)


class Bitrix24Client:
    def __init__(self, settings: Settings):
        self.bx24 = Bitrix24(settings.bx24_url)
        self.group_id = settings.bx24_group_id

    def get_stages(self) -> dict[str, Any]:
        return self.bx24.callMethod("task.stages.get", entityId=self.group_id)  # type: ignore[no-any-return]

    def get_tasks(
        self, stage_id: str, use_or_filter: bool = False
    ) -> list[dict[str, Any]]:
        tasks: list[dict[str, Any]] = []
        counter = 0
        batch_size = 100

        filter_params: dict[str, Any] = (
            {"STAGE_ID": [0, stage_id]} if use_or_filter else {"STAGE_ID": stage_id}
        )
        filter_params["GROUP_ID"] = self.group_id

        while True:
            batch = self.bx24.callMethod(
                "tasks.task.list",
                start=counter,
                order={"SORTING": "DESC"},
                filter=filter_params,
            )

            if not batch or "tasks" not in batch:
                break

            tasks.extend(batch["tasks"])  # type: ignore[arg-type]

            if len(batch["tasks"]) < batch_size:
                break

            counter += batch_size
            logger.debug(f"Retrieved {len(tasks)} tasks so far for stage {stage_id}")

        logger.info(f"Retrieved {len(tasks)} tasks for stage {stage_id}")
        return tasks

    def get_task_tags(self, task_id: str) -> list[str]:
        tags = self.bx24.callMethod("task.item.gettags", taskId=task_id)
        return tags if tags else []  # type: ignore[return-value, no-any-return]

    def get_task(self, task_id: str) -> dict[str, Any]:
        return self.bx24.callMethod("tasks.task.get", taskId=task_id)  # type: ignore[no-any-return]
