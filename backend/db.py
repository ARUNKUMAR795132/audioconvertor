from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from pathlib import Path

DATABASE_URL = "sqlite:///./data/manipuri.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db() -> None:
    schema_path = Path("data/schema.sql")
    if schema_path.exists():
        with engine.begin() as conn:
            conn.exec_driver_sql(schema_path.read_text())

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
