import requests


def test_crear_y_listar_tarea(base_url, auth_headers):
    tarea_payload = {
        "title": "Primera tarea automatizada",
        "description": "Verificar creacion y consulta con pytest",
        "status": "pending",
        "priority": "medium",
    }

    resp_crear = requests.post(
        f"{base_url}/tasks",
        json=tarea_payload,
        headers=auth_headers,
        timeout=5,
    )
    assert resp_crear.status_code in (200, 201)

    resp_listar = requests.get(f"{base_url}/tasks", headers=auth_headers, timeout=5)
    assert resp_listar.status_code == 200

    cuerpo = resp_listar.json()
    tareas = cuerpo.get("items") if isinstance(cuerpo, dict) else cuerpo
    assert isinstance(tareas, list)
    assert any(t.get("title") == "Primera tarea automatizada" for t in tareas)


def test_crear_tarea_sin_token(base_url):
    resp = requests.post(
        f"{base_url}/tasks",
        json={
            "title": "Tarea sin autorizacion",
            "description": "No deberia crearse",
            "status": "pending",
            "priority": "low",
        },
        timeout=5,
    )
    assert resp.status_code == 401


def test_crear_tarea_datos_invalidos(base_url, auth_headers):
    resp = requests.post(
        f"{base_url}/tasks",
        json={
            "title": "",
            "description": "Titulo vacio y estado invalido",
            "status": "inventado",
            "priority": "medium",
        },
        headers=auth_headers,
        timeout=5,
    )
    assert resp.status_code in (400, 422)


def test_listar_tareas_sin_token(base_url):
    resp = requests.get(f"{base_url}/tasks", timeout=5)
    assert resp.status_code == 401