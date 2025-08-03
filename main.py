from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_form(request: Request):
    return templates.TemplateResponse("form.html", {"request": request, "error": None})

@app.post("/submit", response_class=HTMLResponse)
async def submit_form(request: Request, name: str = Form(...), age: int = Form(...)):
    if age <= 18:
        return templates.TemplateResponse(
            "form.html",
            {"request": request, "error": "Age must be greater than 18."}
        )
    return templates.TemplateResponse(
        "success.html",
        {"request": request, "name": name, "age": age}
    )