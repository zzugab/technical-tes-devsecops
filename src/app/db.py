import os
from pathlib import Path
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import declarative_base, sessionmaker

password = Path(os.environ["DB_PASSWORD_FILE"]).read_text().rstrip("\r\n")
if not password:
    raise RuntimeError("Database password file is empty")
url = URL.create(
    "postgresql+psycopg",
    username=os.environ.get("DB_USER", "crud_app"),
    password=password,
    host=os.environ.get("DB_HOST", "db"),
    port=5432,
    database=os.environ.get("DB_NAME", "crud"),
)
engine = create_engine(url, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
