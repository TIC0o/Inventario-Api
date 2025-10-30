
from locust import HttpUser, task, between

class UsuarioInventario(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def listar(self):
        self.client.get("/api/productos")

    @task(1)
    def crear(self):
        self.client.post("/api/productos", json={"nombre": "Prod Locust", "precio": 9.99, "stock": 5})

    @task(2)
    def actualizar(self):
        # Asumimos ID 1 para simplificar; en pruebas reales, obtenga IDs válidos
        self.client.put("/api/productos/1/stock", json={"cantidad": 15})
