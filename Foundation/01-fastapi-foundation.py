from fastapi import FastAPI
import uvicorn

app = FastAPI(
  title="FastAPI Foundation",
  description=(
    "A simple FastAPI application with a health check endpoint. "
    "This application serves as a foundation for building more complex FastAPI applications."
  ),
  version="0.1.0",
  docs_url="/docs",
  redoc_url="/redoc",
  openapi_url="/openapi.json"
)

@app.get("/")
async def read_root():
  """Root endpoint that returns a simple JSON response."""
  return {"message": "Hello, FastAPI Foundation!", "status": "healthy"}

@app.get("/health")
async def health_check():
  """Health check endpoint that returns a simple JSON response indicating the service is healthy."""
  return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "01-fastapi-foundation:app",
        host="127.0.0.1",
        port=8001,
        reload=True,
    )