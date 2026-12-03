from peewee import AutoField, CharField

from modelos.base_model import BaseModel


class Cliente(BaseModel):
    id = AutoField()
    nombre = CharField(max_length=100)
    email = CharField(max_length=191, unique=True)
    telefono = CharField(max_length=25, null=True)

    class Meta:
        table_name = "clientes"
