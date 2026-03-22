from fastapi import FastAPI
from src.books.routes import book_router
from contextlib import asynccontextmanager  # determines which code / part of app will run at the start or at the end
from src.db.main import init_db


# [Life span events] setting which logic to start running first at the start of the serevre as well as when the server is stop (end of the application)
@asynccontextmanager
async def life_span(app:FastAPI):
    
    print("Server is strting....")
    await init_db()
    yield
    print("Server has been stopped")

version = "v1"
app = FastAPI(
    title="Bookly",
    description="A REST AOI for a book review service",
    version=version,
    lifespan=life_span # registering life span
)

app.include_router(book_router, prefix=f"/api/{version}/books", tags=['books'])
