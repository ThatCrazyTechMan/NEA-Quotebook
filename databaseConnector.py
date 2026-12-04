import os
import sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database_Settings import postgresql as settings

# Created once, when this module is first imported, and shared by every request.
# The container's Postgres runs with max_connections=10 (3 reserved for superusers),
# so pool_size + max_overflow is kept at 7.

url = os.environ["DATABASE_URL"]

engine = create_engine(
    url,
    pool_size=5,
    max_overflow=2,
    pool_pre_ping=True,
    echo=False,
)

# Factory for sessions, also created once.
SessionLocal = sessionmaker(bind=engine)


def get_session():
    """Return a new, short-lived session that borrows a connection from the shared pool."""
    return SessionLocal()

quoteIfReserved = engine.dialect.identifier_preparer.quote
