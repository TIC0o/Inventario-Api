
from flask import Flask, request, jsonify
from .db import db
from .models import Producto

def create_app(testing: bool = False):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:" if testing else "sqlite:///inventario.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)

    with app.app_context():
        db.create_all()
        
    @app.get("/")
    def health():
        return {
            "status": "ok",
            "endpoints": [
                "GET /api/productos",
                "POST /api/productos",
                "PUT /api/productos/<id>/stock",
                "DELETE /api/productos/<id>"
            ]
    }

    @app.post("/api/productos")
    def crear_producto():
        data = request.get_json(force=True, silent=True) or {}
        nombre = data.get("nombre")
        precio = data.get("precio")
        stock = data.get("stock", 0)
        if not nombre or not isinstance(precio, (int, float)) or not isinstance(stock, int):
            return jsonify({"error": "Datos inválidos"}), 400
        p = Producto(nombre=nombre.strip(), precio=float(precio), stock=int(stock))
        db.session.add(p)
        db.session.commit()
        return jsonify({"id": p.id, "nombre": p.nombre, "precio": p.precio, "stock": p.stock}), 201

    @app.get("/api/productos")
    def listar_productos():
        page = int(request.args.get("page", 1))
        per_page = min(int(request.args.get("per_page", 10)), 50)
        query = Producto.query.order_by(Producto.id.asc())
        pagination = query.paginate(page=page, per_page=per_page, error_out=False)
        items = [ {"id": x.id, "nombre": x.nombre, "precio": x.precio, "stock": x.stock} for x in pagination.items ]
        return jsonify({"items": items, "page": page, "per_page": per_page, "total": pagination.total})

    @app.put("/api/productos/<int:pid>/stock")
    def actualizar_stock(pid: int):
        data = request.get_json(force=True, silent=True) or {}
        cantidad = data.get("cantidad")
        if not isinstance(cantidad, int):
            return jsonify({"error": "Cantidad inválida"}), 400
        p = Producto.query.get(pid)
        if not p:
            return jsonify({"error": "No encontrado"}), 404
        p.stock = cantidad
        db.session.commit()
        return jsonify({"id": p.id, "stock": p.stock})

    @app.delete("/api/productos/<int:pid>")
    def eliminar_producto(pid: int):
        p = Producto.query.get(pid)
        if not p:
            return jsonify({"error": "No encontrado"}), 404
        db.session.delete(p)
        db.session.commit()
        return "", 204

    return app

# Runner para `python -m flask run` (FLASK_APP=src/inventario/app.py)
app = create_app()
