import certifi

from sqlalchemy import create_engine
from sqlalchemy.engine import URL, make_url
from sqlalchemy.orm import declarative_base, sessionmaker

from app.core.config import settings


connect_args = {}

if settings.use_cloud_database:

    DATABASE_URL = make_url(
        settings.DATABASE_URL.get_secret_value()
    )

    if DATABASE_URL.drivername not in (
        "postgresql",
        "postgresql+psycopg",
        "postgres",
    ):
        raise ValueError("Unsupported database driver.")

    DATABASE_URL = DATABASE_URL.set(
        drivername="postgresql+psycopg"
    )

    DATABASE_URL = DATABASE_URL.update_query_dict({
        "sslmode": "verify-full",
        "sslrootcert": certifi.where(),
    })

    connect_args = {
        "connect_timeout": 30,
        "prepare_threshold": None,
    }

else:

    DATABASE_URL = URL.create(
        drivername="postgresql+psycopg",
        username=settings.DB_USER,
        password=settings.DB_PASSWORD,
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        database=settings.DB_NAME,
    )


engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=5,
    pool_recycle=300,
    connect_args=connect_args,
    echo=False,
    hide_parameters=True,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
