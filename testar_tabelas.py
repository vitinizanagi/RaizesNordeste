from sqlalchemy import inspect, text
from app.infrastructure.database import motor as engine, Base
from app.infrastructure.models import unidade, produto  # registra os models

Base.metadata.create_all(bind=engine)

with engine.connect() as conn:
    print("Banco:", conn.execute(text("SELECT DATABASE(), @@port")).fetchone())

print("Tabelas no banco:", inspect(engine).get_table_names())