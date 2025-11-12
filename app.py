from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from memory import Memory
from reasoning import Thinker

app = FastAPI()
templates = Jinja2Templates(directory="templates")

memory = Memory()
thinker = Thinker()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    thoughts = memory.get_all_thoughts()
    return templates.TemplateResponse("index.html", {"request": request, "thoughts": thoughts, "response": None})

@app.post("/reflect", response_class=HTMLResponse)
async def reflect(request: Request, thought: str = Form(...)):
    memory.add_thought(thought)
    reflection = thinker.reflect(thought)
    thoughts = memory.get_all_thoughts()
    return templates.TemplateResponse("index.html", {"request": request, "thoughts": thoughts, "response": reflection})

