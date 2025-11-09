import logging
import os
import sys
from datetime import datetime

LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

# Corrected path logic:
# 1. Define the logs directory
logs_path = os.path.join(os.getcwd(), "logs")
# 2. Create the directory
os.makedirs(logs_path, exist_ok=True)
# 3. Define the full file path
LOG_FILE_PATH = os.path.join(logs_path, LOG_FILE)


logging.basicConfig(
    level=logging.INFO,
    format="[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE_PATH),  # Logs to the file
        logging.StreamHandler(sys.stdout)    # Logs to the console
    ]
)

# if __name__ == "__main__":
#     logging.info('Checking First Log')