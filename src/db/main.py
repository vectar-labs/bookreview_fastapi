from sqlmodel import create_engine, text, SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine
from src.config import Config


engine = AsyncEngine(
    create_engine(
    url=Config.DATABASE_URL,
    echo=True
)
)

# lifespan event that will start at the start of the application
async def init_db():
    async with engine.begin() as conn:
        # create database tables 
        from src.books.models import Book
        
        await conn.run_sync(SQLModel.metadata.create_all) # will sacn all models created by SQLModel and create tables
        
        