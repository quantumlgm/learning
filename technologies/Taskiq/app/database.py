


from enum import StrEnum

from config import settings
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy import Enum
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class ClientStatus(StrEnum):
    PENDING="pending"
    COMPLETED="completed"
    FAILED="failed"


class Base(DeclarativeBase):
    pass


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str]
    amnout: Mapped[int]
    status: Mapped[ClientStatus] = mapped_column(
        Enum(ClientStatus, name="client_status")
    )


engine = create_async_engine(settings.db_dsn)
sessionmaker = async_sessionmaker(bind=engine, expire_on_commit=False)


async def get_db():
    async with sessionmaker() as session:
        yield session