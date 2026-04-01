from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
import os
from pipeline import TextPreprocessor

class ProcessRequest(BaseModel):
    text: str
    lowercase: bool = True
    remove_punctuation: bool = True
    remove_stopwords: bool = True
    remove_numbers: bool = False
    lemmatize: bool = True
    handle_emojis: str = "remove"

app = FastAPI(
    title="NLP Preprocessing API",
    description="A robust text preprocessing API built with spaCy.",
    version="1.0.0"
)

static_dir = os.path.join(os.path.dirname(__file__), "static")
if not os.path.exists(static_dir):
    os.makedirs(static_dir)

app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    index_path = os.path.join(static_dir, "index.html")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            return HTMLResponse(content=f.read())
    return HTMLResponse(content="<h1>Static files not found.</h1>", status_code=404)

@app.post("/api/process")
async def process_text(request: ProcessRequest):
    try:
        processor = TextPreprocessor(
            lowercase=request.lowercase,
            remove_punctuation=request.remove_punctuation,
            remove_stopwords=request.remove_stopwords,
            remove_numbers=request.remove_numbers,
            lemmatize=request.lemmatize,
            handle_emojis=request.handle_emojis
        )
        
        result = processor.process(request.text)
        return JSONResponse(content={"status": "success", "data": result})
        
    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "detail": str(e)})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
