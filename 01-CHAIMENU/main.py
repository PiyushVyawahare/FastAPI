from fastapi import FastAPI, HTTPException, Query
from models import MenuItem, MenuResponse
from data import menu_items

app = FastAPI(
  title="Chai Point menu API",
  description=(
    "Read only menu API for mobile/web app"
    "Designed with love by Piyush Vyawahare in FastAPI"
  )
)

@app.get("/")
def root():
  return {
    "message": "Welcome to the Chai Point Menu API",
    "status": "healthy"
  }

@app.get("/menu", response_model=MenuResponse)
def get_menu(category: str | None = Query(default=None, description="Filter menu items by categories like chai, tea, coffee, snacks")):
  if category:
    filtered = [item for item in menu_items if item["category"] == category.lower()]
    if not filtered:
      raise HTTPException(status_code=404, detail=f"No item found for category: {category}")
    return MenuResponse(count=len(filtered), menu=filtered)
  return MenuResponse(count=len(menu_items), menu=menu_items)

@app.get("/menu/{item_id}", response_model=MenuItem)
def get_menu_item(item_id: int):
  item = next((item for item in menu_items if item["id"] == item_id), None)
  if not item:
    raise HTTPException(status_code=404, detail=f"Menu item with id {item_id} not found")
  return item

