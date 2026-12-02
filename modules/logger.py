from datetime import datetime
import os


class Logger:

    def __init__(self, log_folder="logs"):
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        self.log_folder = os.path.join(project_root, log_folder)

        os.makedirs(self.log_folder, exist_ok=True)

        log_name = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".log"

        self.log_path = os.path.join(self.log_folder, log_name)

    def log(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        line = f"[{timestamp}] {message}"

        print(line)

        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(line + "\n")