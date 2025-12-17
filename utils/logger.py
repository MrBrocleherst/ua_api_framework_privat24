from loguru import logger

logger.add("logs/test_log.log", rotation="500 KB", level="INFO", backtrace=True, diagnose=True)

def get_logger():
    return logger
