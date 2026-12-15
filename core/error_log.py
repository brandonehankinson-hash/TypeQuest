from datetime import datetime
from config import ERROR_LOG_PATH

def logError(message):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    message = f"[{time}] {message}"
    try:
        with open(ERROR_LOG_PATH, "a") as f:
            f.write(message + "\n")
    except OSError as e:
        print(f"Failed to log error: {e}")