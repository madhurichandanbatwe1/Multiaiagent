
import subprocess
import threading
import time
import sys

from dotenv import load_dotenv

from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

load_dotenv()


def run_backend():
    try:
        logger.info("Starting backend service...")

        subprocess.run(
            [
                sys.executable,
                "-m",
                "uvicorn",
                "app.backend.api:app",
                "--host",
                "127.0.0.1",
                "--port",
                "9999"
            ],
            check=True
        )

    except subprocess.CalledProcessError as e:
        logger.exception("Problem with backend service")
        raise CustomException("Failed to start backend", e)

    except Exception as e:
        logger.exception("Unexpected backend error")
        raise CustomException("Backend service error", e)


def run_frontend():
    try:
        logger.info("Starting frontend service...")

        subprocess.run(
            [
                sys.executable,
                "-m",
                "streamlit",
                "run",
                "app/frontend/ui.py"
            ],
            check=True
        )

    except subprocess.CalledProcessError as e:
        logger.exception("Problem with frontend service")
        raise CustomException("Failed to start frontend", e)

    except Exception as e:
        logger.exception("Unexpected frontend error")
        raise CustomException("Frontend service error", e)


if __name__ == "__main__":

    try:
        # Step 1: Start backend in a separate thread
        backend_thread = threading.Thread(
            target=run_backend,
            daemon=True
        )

        backend_thread.start()

        logger.info("Backend thread started")

        # Step 2: Allow backend some time to initialize
        time.sleep(3)

        # Step 3: Start frontend in the main thread
        run_frontend()

    except KeyboardInterrupt:
        logger.info("Application stopped by user")

    except CustomException as e:
        logger.exception(f"Application startup failed: {str(e)}")
        raise
