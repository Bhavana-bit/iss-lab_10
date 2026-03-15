from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Mount static files (CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Set up Jinja2 templates
templates = Jinja2Templates(directory="templates")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

@app.get("/hobbies")
async def hobbies(request: Request):
    return templates.TemplateResponse("hobbies.html", {"request": request})

@app.get("/resume")
async def resume(request: Request):
    return templates.TemplateResponse("resume.html", {"request": request})
