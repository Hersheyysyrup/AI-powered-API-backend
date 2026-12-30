import os
from datetime import datetime
from dotenv import load_dotenv

from sqlalchemy import JSON, create_engine, func
from sqlalchemy import DeclarativeBase, Mapped, mapped_column

load_dotenv()
url = f"postgresql+psycopg://postgres:{os.environ['POSTGRES_PASSWORD']}@localhost:5433/maintenance"
engine = create_engine(url)

class Base(DeclarativeBase):
    pass

class Record(Base):
    __tablename__ = "records"
    id: Mapped[int] = mapped_column(primary_key = True)
    created_at: Mapped[datetime] = mapped_column(server_default = func.now() )
    reading: Mapped[dict] = mapped_column(JSON)
    failure_probablity: Mapped[float]
    anomaly: Mapped[bool]