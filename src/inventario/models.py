
from dataclasses import dataclass
from .db import db

@dataclass
class Producto(db.Model):
    id: int
    nombre: str
    precio: float
    stock: int

    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False, default=0)
