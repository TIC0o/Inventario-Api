
import json
import pytest
from src.inventario.app import create_app

@pytest.fixture
def client():
    app = create_app(testing=True)
    app.config.update(TESTING=True)
    return app.test_client()

def test_crear_y_listar_producto(client):
    # Crear
    resp = client.post("/api/productos", json={"nombre": "Lapiz", "precio": 1.5, "stock": 10})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["nombre"] == "Lapiz"
    # Listar
    resp2 = client.get("/api/productos")
    assert resp2.status_code == 200
    items = resp2.get_json()["items"]
    assert any(i["nombre"] == "Lapiz" for i in items)

def test_validaciones_creacion(client):
    # Faltan campos
    resp = client.post("/api/productos", json={"nombre": "", "precio": "x"})
    assert resp.status_code == 400

def test_actualizar_stock(client):
    # Crear
    client.post("/api/productos", json={"nombre": "Borrador", "precio": 0.9, "stock": 5})
    # PUT stock
    resp = client.put("/api/productos/1/stock", json={"cantidad": 20})
    assert resp.status_code == 200
    assert resp.get_json()["stock"] == 20

def test_eliminar_producto(client):
    client.post("/api/productos", json={"nombre": "Regla", "precio": 2.0, "stock": 3})
    resp = client.delete("/api/productos/1")
    assert resp.status_code == 204
    # validar que ya no exista
    resp2 = client.delete("/api/productos/1")
    assert resp2.status_code == 404
