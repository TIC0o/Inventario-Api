
# API Inventario 
## Eliecer Guevara Fuentes
API REST en **Flask** con persistencia **SQLite/SQLAlchemy** y pipeline de testing integrado: **pytest + coverage.py + Behave (BDD) + Locust (carga)**.

## Instalación con Poetry (recomendado)
```bash
poetry install
poetry run flask --version
```

### Ejecutar tests y cobertura
```bash
poetry run pytest
```

### Ejecutar BDD (Behave)
```bash
poetry run behave
```

### Ejecutar pruebas de carga (Locust)
```bash
poetry run locust -f locustfile.py --host=http://localhost:5000
```

## Instalación con pip (alternativa)
```bash
python -m venv .venv
source .venv/Scripts/activate 
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest -v --cov=src --cov-report=html
```

## Ejecutar la API
```bash
export FLASK_APP=src/inventario/app.py
python -m flask run --debug
# o con Poetry:
poetry run python -m flask run --debug
```

## Endpoints
- `POST /api/productos` — Crear producto `{nombre, precio, stock}`
- `GET /api/productos` — Listar productos `?page=1&per_page=10`
- `PUT /api/productos/<id>/stock` — Actualizar stock `{cantidad}`
- `DELETE /api/productos/<id>` — Eliminar producto

## Estructura
```
src/inventario/
  __init__.py
  app.py
  models.py
  db.py
tests/
  test_app.py
features/
  inventario.feature
  steps/inventario_steps.py
locustfile.py
.github/workflows/ci.yml
pyproject.toml
requirements.txt
```

## Make (opcional)
```bash
make test        # pytest + coverage
make behave      # BDD
make run         # API
make load        # Locust
```
## Imagenes de evidencia

- **Files covertura**
  
![alt text](img/Files.png)
- **Functions Covertura**
  
![alt text](img/Functions.png)
- **Classes Covertura**
  
![alt text](img/Classes.png)
