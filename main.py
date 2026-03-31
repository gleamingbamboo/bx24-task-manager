import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

from bx24_task_manager.cli import main

if __name__ == "__main__":
    main()
