import requests


def test_resumen_dashboard_autenticado(base_url, auth_headers):
    resp = requests.get(f"{base_url}/dashboard/summary", headers=auth_headers, timeout=5)
    assert resp.status_code == 200
    assert isinstance(resp.json(), dict)


def test_resumen_dashboard_sin_token(base_url):
    resp = requests.get(f"{base_url}/dashboard/summary", timeout=5)
    assert resp.status_code == 401

def test_resumen_dashboard_cambia_al_crear_tarea(base_url, auth_headers):
    resumen_antes = requests.get(
        f"{base_url}/dashboard/summary",
        headers=auth_headers,
        timeout=5,
    )
    assert resumen_antes.status_code == 200
    datos_antes = resumen_antes.json()

    resp_tarea = requests.post(
        f"{base_url}/tasks",
        json={
            "title": "Tarea para validar resumen",
            "description": "Comprobar actualizacion del dashboard",
            "status": "pending",
            "priority": "high",
        },
        headers=auth_headers,
        timeout=5,
    )
    assert resp_tarea.status_code in (200, 201)

    resumen_despues = requests.get(
        f"{base_url}/dashboard/summary",
        headers=auth_headers,
        timeout=5,
    )
    assert resumen_despues.status_code == 200
    datos_despues = resumen_despues.json()

    assert datos_despues != datos_antes