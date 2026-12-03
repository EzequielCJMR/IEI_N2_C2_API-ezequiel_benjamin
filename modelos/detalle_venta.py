from peewee import (
    AutoField,
    DecimalField,
    ForeignKeyField,
    IntegerField,
)

from modelos.base_model import BaseModel
from modelos.producto import Producto
from modelos.venta import Venta


class DetalleVenta(BaseModel):
    id = AutoField()
    venta = ForeignKeyField(
        Venta,
        backref="detalles",
        on_delete="RESTRICT",
    )
    producto = ForeignKeyField(
        Producto,
        backref="detalles_venta",
        on_delete="RESTRICT",
    )
    cantidad = IntegerField()
    precio_unitario = DecimalField(
        max_digits=10,
        decimal_places=2,
        auto_round=True,
    )

    class Meta:
        table_name = "detalles_venta"
        indexes = ((("venta", "producto"), True),)
