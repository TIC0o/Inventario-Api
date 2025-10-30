
from behave import given, when, then
from src.inventario.app import create_app

@given('un API limpio')
def step_api_limpio(context):
    app = create_app(testing=True)
    app.config.update(TESTING=True)
    context.client = app.test_client()

@when('creo un producto con nombre "{nombre}", precio {precio:f} y stock {stock:d}')
def step_crear_producto(context, nombre, precio, stock):
    resp = context.client.post("/api/productos", json={"nombre": nombre, "precio": precio, "stock": stock})
    context.last_status = resp.status_code

@then('el listado debe contener un producto llamado "{nombre}"')
def step_listado_contiene(context, nombre):
    resp = context.client.get("/api/productos")
    items = resp.get_json()["items"]
    assert any(i["nombre"] == nombre for i in items)
