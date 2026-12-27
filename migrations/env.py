from alembic import context
from sqlalchemy import create_engine

from app.config import settings
from app.models import invoice, user  # noqa: F401  (importing it registers the table on Base)
from app.models.base import Base

# Alembic compares these tables with the real database.
with create_engine(settings.database_url).connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
