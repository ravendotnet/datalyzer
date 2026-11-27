from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from models import Profile

app = FastAPI()

templates = Jinja2Templates(directory="templates")

profiles = [
    Profile(1, "Raven", 23),
    Profile(2, "Antlan", 35)
]

@app.get("/check", include_in_schema=False)
def profile():
    return profiles

@app.get("/", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"profiles": profiles})


