import logging
import os
from datetime import datetime

def get_logger(pipeline_name="general"):
    
    log_filename = f"{pipeline_name}_{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
    
    logs_path = os.path.join(os.getcwd(), "logs")
    os.makedirs(logs_path, exist_ok=True)
    LOG_FILE_PATH = os.path.join(logs_path, log_filename)

    
    if not logging.getLogger().hasHandlers():
        logging.basicConfig(
            filename=LOG_FILE_PATH,
            format="[%(asctime)s] %(lineno)d %(name)s - %(levelname)s - %(message)s",
            level=logging.INFO,
        )
        
    logger = logging.getLogger(pipeline_name)
    return logger