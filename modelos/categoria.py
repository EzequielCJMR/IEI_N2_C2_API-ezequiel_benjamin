from peewee import AutoField, CharField

from modelos.base_model import BaseModel


class Categoria(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=100, unique=True)
    descripcion = CharField(max_length=255, null=True)

    class Meta:
        table_name = "categorias"
