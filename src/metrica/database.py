from sqlalchemy import create_engine

from metrica.config import DATABASE_FILE

engine = create_engine(
    f"sqlite:///{DATABASE_FILE}",
    future=True,
)pass
