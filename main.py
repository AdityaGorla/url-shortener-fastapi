from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import random
import string

from database import SessionLocal, engine, URLModel, get_db, Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

from pydantic import BaseModel

class URLRequest(BaseModel):
    url: str

# ... (rest of code) ...

@app.post("/shorten")
def shorten_url(request: URLRequest, db: Session = Depends(get_db)):
    code = generate_code()
    new_url = URLModel(code=code, original_url=request.url)
    db.add(new_url)
    db.commit()
    db.refresh(new_url)
    return {"short_url": f"http://127.0.0.1:8000/{code}"}

@app.get("/{code}")
def redirect_url(code: str, db: Session = Depends(get_db)):
    db_url = db.query(URLModel).filter(URLModel.code == code).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")

    db_url.clicks += 1
    db.commit()
    return RedirectResponse(db_url.original_url)

@app.get("/stats/{code}")
def get_stats(code: str, db: Session = Depends(get_db)):
    db_url = db.query(URLModel).filter(URLModel.code == code).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    return {"original_url": db_url.original_url, "clicks": db_url.clicks}
