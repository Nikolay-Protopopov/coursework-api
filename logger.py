import logging
from pathlib import Path
LOG_FILE = Path("logs/backup.log")
Path("logs").mkdir(exist_ok=True)
logging.basicConfig(
    filename="logs/backup.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def show_logs():
    ### Просмотр логов
    if not LOG_FILE.exists():
        print("Файл логов отсутствует.")
        return
    with open("logs/backup.log", "r", encoding="utf-8") as file:
        print(file.read())
