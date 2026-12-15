import requests


def test_registro_y_login_exitoso(base_url, nuevo_usuario):
    resp_registro = requests.post(f"{base_url}/auth/register", json=nuevo_usuario, timeout=5)
    assert resp_registro.status_code in (200, 201)

    resp_login = requests.post(f"{base_url}/auth/login", json=nuevo_usuario, timeout=5)
    assert resp_login.status_code == 200
    datos = resp_login.json()
    token = datos.get("access_token") or datos.get("accessToken") or datos.get("token")
    assert token


def test_registro_usuario_duplicado(base_url, nuevo_usuario):
    primera = requests.post(f"{base_url}/auth/register", json=nuevo_usuario, timeout=5)
    assert primera.status_code in (200, 201)

    duplicada = requests.post(f"{base_url}/auth/register", json=nuevo_usuario, timeout=5)
    assert duplicada.status_code in (400, 409, 422)


def test_login_credenciales_invalidas(base_url, nuevo_usuario):
    resp = requests.post(
        f"{base_url}/auth/login",
        json={"username": nuevo_usuario["username"], "password": "ClaveIncorrecta-999@"},
        timeout=5,
    )
    assert resp.status_code in (400, 401)


def test_logout_invalida_sesion(base_url, nuevo_usuario):
    requests.post(f"{base_url}/auth/register", json=nuevo_usuario, timeout=5)
    resp_login = requests.post(f"{base_url}/auth/login", json=nuevo_usuario, timeout=5)
    assert resp_login.status_code == 200

    datos = resp_login.json()
    token = datos.get("access_token") or datos.get("accessToken") or datos.get("token")
    headers = {"Authorization": f"Bearer {token}"}

    resp_logout = requests.post(f"{base_url}/auth/logout", headers=headers, timeout=5)
    assert resp_logout.status_code in (200, 204)

def test_acceso_denegado_con_token_tras_logout(base_url, nuevo_usuario):
    requests.post(f"{base_url}/auth/register", json=nuevo_usuario, timeout=5)
    resp_login = requests.post(f"{base_url}/auth/login", json=nuevo_usuario, timeout=5)
    assert resp_login.status_code == 200

    datos = resp_login.json()
    token = datos.get("access_token") or datos.get("accessToken") or datos.get("token")
    assert token
    headers = {"Authorization": f"Bearer {token}"}

    resp_logout = requests.post(f"{base_url}/auth/logout", headers=headers, timeout=5)
    assert resp_logout.status_code in (200, 204)

    resp_tareas = requests.get(f"{base_url}/tasks", headers=headers, timeout=5)
    assert resp_tareas.status_code == 401