from datetime import datetime
from decimal import Decimal

from peewee import AutoField, CharField, DateTimeField, DecimalField, ForeignKeyField

from modelos.base_model import BaseModel
from modelos.cliente import Cliente


class Venta(BaseModel):
    id = AutoField()
    codigo = CharField(max_length=20, unique=True)
    cliente = ForeignKeyField(
        Cliente,
        backref="ventas",
        on_delete="RESTRICT",
    )
    fecha = DateTimeField(default=datetime.now)
    total = DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal("0.00"),
        auto_round=True,
    )

    class Meta:
        table_name = "ventas"
