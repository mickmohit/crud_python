from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database URL - Consider moving this to environment variables in production
SQLALCHEMY_DATABASE_URL = "postgresql://neondb_owner:npg_zQJLT6AV0cfW@ep-soft-flower-a1zgt1qi-pooler.ap-southeast-1.aws.neon.tech/bookStore?sslmode=require"

# Create SQLAlchemy engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_pre_ping=True,  # Test connections for liveness
    echo=True  # Enable SQL query logging (disable in production)
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for models
Base = declarative_base()

def get_db():
    """Dependency that provides a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    """Create all tables in the database."""
    Base.metadata.create_all(bind=engine)

# Optional: Add this if you want to create tables when this module is imported
# create_tables()