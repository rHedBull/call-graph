from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker

engine = None
SessionLocal = None


async def init_db(database_url: str):
    global engine, SessionLocal
    engine = create_async_engine(database_url)
    SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


async def get_db():
    async with SessionLocal() as session:
        yield session
