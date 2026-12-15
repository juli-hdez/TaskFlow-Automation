import requests

BASE_URL = "http://127.0.0.1:8000/api/v1"


def test_health_o_docs_disponible():
    response = requests.get("http://127.0.0.1:8000/docs", timeout=5)
    assert response.status_code == 200
    