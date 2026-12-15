import uuid
import pytest
import requests

BASE_URL = "http://127.0.0.1:8000/api/v1"


@pytest.fixture
def base_url():
    return BASE_URL


@pytest.fixture
def nuevo_usuario():
    sufijo = uuid.uuid4().hex[:8]
    return {"username": f"qa_user_{sufijo}", "password": "TaskFlow-2026@"}


@pytest.fixture
def auth_headers(base_url, nuevo_usuario):
    resp_reg = requests.post(f"{base_url}/auth/register", json=nuevo_usuario, timeout=5)
    assert resp_reg.status_code in (200, 201)

    resp_login = requests.post(f"{base_url}/auth/login", json=nuevo_usuario, timeout=5)
    assert resp_login.status_code == 200

    datos = resp_login.json()
    token = datos.get("access_token") or datos.get("accessToken") or datos.get("token")
    assert token
    return {"Authorization": f"Bearer {token}"}