import logging
import os
from datetime import datetime

# Generate log file name (Windows-compatible timestamp)
log_file = f"{datetime.now().strftime('%d-%m-%Y_%H-%M-%S')}.log"

# Get project root directory
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create logs directory path
logs_path = os.path.join(project_root, "logs")

# Create logs directory if it doesn't exist
os.makedirs(logs_path, exist_ok=True)

# Create complete log file path
log_file_path = os.path.join(logs_path, log_file)

# Configure logging
logging.basicConfig(
    filename=log_file_path,
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

### Test logging script:
#logging.info(msg="Logger initialized successfully!")
#logging.warning(msg="This is a warning message.")
#logging.error(msg="This is an error message.")