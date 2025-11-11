from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from .database import engine
from .models import contacts
import databases

app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

database = databases.Database(engine.url)

@app.on_event("startup")
async def startup():
    await database.connect()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()

# Главная страница
@app.get("/")
async def index(request: Request):
    query = contacts.select()
    all_contacts = await database.fetch_all(query)
    return templates.TemplateResponse("index.html", {"request": request, "contacts": all_contacts})

# Создание нового контакта
@app.get("/add")
async def add_contact_form(request: Request):
    return templates.TemplateResponse("contact_form.html", {"request": request, "contact": None})

@app.post("/add")
async def add_contact(
    name: str = Form(...),
    email: str = Form(...),
    phone_mobile: str = Form(...),
    phone_work: str = Form(...),
):
    query = contacts.insert().values(
        name=name, email=email, phone_mobile=phone_mobile, phone_work=phone_work
    )
    await database.execute(query)
    return RedirectResponse("/", status_code=303)

# Редактирование контакта
@app.get("/edit/{contact_id}")
async def edit_contact_form(request: Request, contact_id: int):
    query = contacts.select().where(contacts.c.id == contact_id)
    contact = await database.fetch_one(query)
    return templates.TemplateResponse("contact_form.html", {"request": request, "contact": contact})

@app.post("/edit/{contact_id}")
async def edit_contact(
    contact_id: int,
    name: str = Form(...),
    email: str = Form(...),
    phone_mobile: str = Form(...),
    phone_work: str = Form(...),
):
    query = contacts.update().where(contacts.c.id == contact_id).values(
        name=name, email=email, phone_mobile=phone_mobile, phone_work=phone_work
    )
    await database.execute(query)
    return RedirectResponse("/", status_code=303)

# Удаление контакта
@app.get("/delete/{contact_id}")
async def delete_contact(contact_id: int):
    query = contacts.delete().where(contacts.c.id == contact_id)
    await database.execute(query)
    return RedirectResponse("/", status_code=303)
