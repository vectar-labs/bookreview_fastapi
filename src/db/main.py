from sqlmodel import create_engine, text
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
        statement = text("SELECT 'hello';") #text function enables to write SQL statement and convert them as SQL Commands
        
        # run statement
        
        result = await conn.execute(statement)
        print(result.all())