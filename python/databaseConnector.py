import os
import sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

url = os.environ["DATABASE_URL"]
engine = create_engine(
    url,
    pool_size=5,
    max_overflow=2,
    pool_pre_ping=True,
    echo=False,
)


sessionFactory = sessionmaker(bind=engine)

def get_session():
    return sessionFactory()

quoteIfReserved = engine.dialect.identifier_preparer.quote
