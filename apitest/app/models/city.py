from peewee import *
from app.models.database import db
from app.models.country import Country


class City(Model):
    id = AutoField()
    country = ForeignKeyField(Country, backref='cities')
    name = CharField(max_length=100)
    isCapital = BooleanField(default=False)

    class Meta:
        database = db
        table_name = 'cities'