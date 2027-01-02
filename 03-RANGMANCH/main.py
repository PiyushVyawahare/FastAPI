from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import create_tables
from routes.reviews import router as reviews_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Code to run when the application starts
    print("Application is starting...")
    create_tables()  # Call the function to create tables
    print("Database tables created successfully.")
    yield
    # Code to run when the application stops
    print("Application is stopping...")

app = FastAPI(
  title="Rangmanch Reviews API",
  description=(
    "This is a simple API for Rangmanch Reviews"
  ),
  lifespan=lifespan
)

app.include_router(reviews_router)

@app.get("/")
def root():
    return {"message": "Welcome to the Rangmanch Reviews API!"}
