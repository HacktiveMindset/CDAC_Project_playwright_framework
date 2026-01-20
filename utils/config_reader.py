
import yaml

class ConfigReader:
    @staticmethod
    def load_env(env):
        path = f"config/environments/{env}.yaml"
        with open(path, "r") as file:
            return yaml.safe_load(file)
