from peewee import *
from app.models.database import db


class Country(Model):
    id = AutoField()
    name = CharField(max_length=100, unique=True)
    population = IntegerField()
    continent = CharField(max_length=50)

    class Meta:
        database = db
        table_name = 'countries'