import logging
import time
from functools import wraps
from pathlib import Path

log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

logging.basicConfig(filename = log_dir / "pipeline.log",
level = logging.INFO,
format = "%(asctime)s %(levelname)s %(message)s,")
logger = logging.getLogger(__name__)

def track_function_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        step_name = func.__name__
        start_time = time.perf_counter()
        logger.info("Starting %s", step_name)

        try:
            result  = func(*args, **kwargs)
        except Exception:
            logger.exception("Failed %s", step_name)
            raise
        elapsed = time.perf_counter() - start_time
        logger.info("Finished %s in %.2f seconds", step_name, elapsed)
        return result

    return wrapper