from fastapi import FastAPI, Request, Depends, Form, HTTPException
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
import models
from database import engine, SessionLocal
import crud


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Рестораны города Казани")

templates = Jinja2Templates(directory="template")

app.mount(
    "/static/", StaticFiles(
        directory="static"
    ),
    name="static"
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
async def reaf_root(request: Request, db: Session = Depends(get_db)):
    restaurants = crud.get_all_restaurant(db)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "restaurants": restaurants
        }
    )

@app.post("/restaurants/")
async def create_restaurant(
    request: Request,
    title: str = Form(...),
    specialization: str = Form(...),
    address: str = Form(None),
    website: str = Form(None),
    contact_phone: str = Form(None),
    db: Session = Depends(get_db)
):
    crud.create_restaurant(db, title, specialization, address, website, contact_phone)
    return RedirectResponse(url="/", status_code=303)

@app.post("/restaurants/{restaurant_id}/delete")
async def delete_restaurant(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    crud.delete_restaurant(db, restaurant_id)
    return RedirectResponse(url="/", status_code=303)

@app.get("/restaurants/{restaurant_id}/edit")
async def edit_restaurant_form(
    request: Request,
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    restaurant = crud.get_restaurant_by_id(db, restaurant_id)

    if not restaurant:
        raise HTTPException(status_code=404, detail="Рестораны не найдены")
    
    restaurants = crud.get_all_restaurant(db)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "restaurants": restaurants,
            "editing_restaurant": restaurant,
        }
    )

@app.post("/restaurants/{restaurant_id}/edit")
async def update_restaurant(
    restaurant_id: int,
    title: str = Form(...),
    specialization: str = Form(...),
    address: str = Form(None),
    website: str = Form(None),
    contact_phone: str = Form(None),
    db: Session = Depends(get_db)
):
    crud.update_todo(db, restaurant_id, title, specialization, address, website, contact_phone)

    return RedirectResponse(url="/", status_code=303)

@app.post("/api/restaurants")
async def create_restaurant_api(
    title: str = Form(...),
    specialization: str = Form(...),
    address: str = Form(None),
    website: str = Form(None),
    contact_phone: str = Form(None),
    db: Session = Depends(get_db)
):
    return crud.create_restaurant(db, title, specialization, address, website, contact_phone)

@app.get("/restaurants/search")
async def search_restaurant(request: Request, specialization: str, db: Session = Depends(get_db)):
    restaurants_search = crud.search_restaurant_by_specialization(db, specialization)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "restaurants_search": restaurants_search
        }
    )