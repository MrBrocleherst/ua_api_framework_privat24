import pytest
import yaml
from utils.api_client import APIClient
from utils.logger import get_logger

logger = get_logger()

with open("config/config.yaml") as f:
    config = yaml.safe_load(f)

client = APIClient()


def test_currency_api_status_code():
    """Проверка, что API возвращает 200"""
    response = client.get_currency_rates()
    assert response.status_code == 200

def test_currency_response_json_structure():
    """Проверка структуры ответа API"""
    response = client.get_currency_rates()
    data = response.json()
    assert isinstance(data, list)
    for currency in data:
        assert "ccy" in currency
        assert "base_ccy" in currency
        assert "buy" in currency
        assert "sale" in currency

@pytest.mark.parametrize("expected_currency", config["expected_currencies"])
def test_expected_currencies_present(expected_currency):
    """Проверка, что нужные валюты присутствуют"""
    response = client.get_currency_rates()
    data = response.json()
    currencies = [c['ccy'] for c in data]
    assert expected_currency in currencies
