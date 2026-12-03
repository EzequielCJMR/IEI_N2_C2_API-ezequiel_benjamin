from peewee import Model

from datos.conexion import conectar


class BaseModel(Model):
    class Meta:
        database = conectar()
        table_settings = ["ENGINE=InnoDB"]
