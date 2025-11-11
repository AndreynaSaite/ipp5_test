from sqlalchemy import Table, Column, Integer, String
from .database import metadata, engine

contacts = Table(
    "contacts",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(100)),
    Column("email", String(100)),
    Column("phone_mobile", String(20)),
    Column("phone_work", String(20)),
)

metadata.create_all(engine)
