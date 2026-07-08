import json
import os


class ConfigLoader:

    def __init__(self):
        self.config = {}

    def load(self):

        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        config_path = os.path.join(project_root, "config", "config.json")

        with open(config_path, "r") as file:
            self.config = json.load(file)

        return self.config