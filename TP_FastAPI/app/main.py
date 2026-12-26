# STEP 5 - main: create the application and plug in the router
from fastapi import FastAPI

from app.routers import books

app = FastAPI(title="Mini Library API")

app.include_router(books.router)
