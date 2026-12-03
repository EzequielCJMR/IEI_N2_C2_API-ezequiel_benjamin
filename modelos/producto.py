from peewee import AutoField, CharField, DecimalField, ForeignKeyField, IntegerField

from modelos.base_model import BaseModel
from modelos.categoria import Categoria


class Producto(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=100)
    descripcion = CharField(max_length=255, null=True)
    precio = DecimalField(max_digits=10, decimal_places=2, auto_round=True)
    stock = IntegerField(default=0)
    categoria = ForeignKeyField(
        Categoria,
        backref="productos",
        on_delete="RESTRICT",
    )

    class Meta:
        table_name = "productos"
