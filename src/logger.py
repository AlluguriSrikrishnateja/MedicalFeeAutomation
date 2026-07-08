import logging
import os


class Logger:

    def __init__(self):

        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        log_path = os.path.join(project_root, "logs", "automation.log")

        logging.basicConfig(
            filename=log_path,
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )

        self.logger = logging.getLogger("MedicalFeeAutomation")

    def get_logger(self):
        return self.logger