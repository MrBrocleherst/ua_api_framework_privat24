import requests
import yaml
from utils.logger import get_logger

logger = get_logger()

class APIClient:
    def __init__(self, config_path="config/config.yaml"):
        with open(config_path) as f:
            config = yaml.safe_load(f)
        self.base_url = config["base_url"]

    def get_currency_rates(self):
        logger.info(f"GET {self.base_url}")
        response = requests.get(self.base_url)
        logger.info(f"Status code: {response.status_code}")
        return response
