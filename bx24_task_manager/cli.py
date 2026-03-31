import logging

from .bitrix24_client import Bitrix24Client
from .config import get_settings

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def main():
    settings = get_settings()

    if not settings.is_configured:
        logger.error("Configuration is missing. Please check .env file.")
        return

    client = Bitrix24Client(settings)
    stages = client.get_stages()

    if not stages:
        logger.warning("No stages retrieved")
        return

    for stage_key, stage_info in stages.items():
        stage_id = str(stage_info.get("ID", ""))
        stage_title = str(stage_info.get("TITLE", "Unknown"))

        logger.info(f"Processing stage: {stage_title} (ID: {stage_id})")
        print("\n" + "=" * 80)
        print(f"TITLE: {stage_title}.        ID: {stage_id}")
        print("=" * 80)

        use_or_filter = stage_title == "New"
        tasks = client.get_tasks(stage_id, use_or_filter)

        if not tasks:
            logger.info(f"No tasks found for stage {stage_title}")
            print("No tasks found for this stage.")
            continue

        for task in tasks:
            task_id = task.get("id", "N/A")
            task_title = task.get("title", "No Title")

            print(f"\nTask ID: {task_id}")
            print(f"Task Name: {task_title}")

            tags = client.get_task_tags(task_id)
            if tags:
                print("Tags:")
                for tag in tags:
                    print(f"  - {tag}")
            else:
                print("Tags: None")

        logger.info(f"Total tasks in stage '{stage_title}': {len(tasks)}")
        print(f"\nCount = {len(tasks)}")


if __name__ == "__main__":
    main()
