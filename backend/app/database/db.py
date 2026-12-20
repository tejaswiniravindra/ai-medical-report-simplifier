from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker, declarative_base, scoped_session
from backend.app.config import Config

Config.ensure_dirs()

DATABASE_URL = Config.DATABASE_URL or f"sqlite:///{Config.DB_PATH.as_posix()}"

if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        echo=False,
        future=True,
    )
else:
    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping=True,
        pool_recycle=300,
        echo=False,
        future=True,
    )

SessionLocal = scoped_session(
    sessionmaker(autocommit=False, autoflush=False, bind=engine)
)

Base = declarative_base()


def init_db() -> None:
    from sqlalchemy import text
    from backend.app.models import entities  # noqa: F401
    Base.metadata.create_all(bind=engine)
    inspector = inspect(engine)
    if inspector.has_table("reports"):
        cols = [c["name"] for c in inspector.get_columns("reports")]
        with engine.connect() as conn:
            if "user_id" not in cols:
                conn.execute(text("ALTER TABLE reports ADD COLUMN user_id VARCHAR(64)"))
                conn.commit()
            if "comprehensive_analysis_json" not in cols:
                conn.execute(text("ALTER TABLE reports ADD COLUMN comprehensive_analysis_json TEXT"))
                conn.commit()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

