from datetime import datetime

class Logger:
    LOG_FILE = "system.log"

    @staticmethod
    def log(message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(Logger.LOG_FILE, "a") as f:
            f.write(f"[{timestamp}] {message}\n")