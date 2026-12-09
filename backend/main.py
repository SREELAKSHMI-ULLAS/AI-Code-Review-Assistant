from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from backend.api.review import router as review_router

ROOT = Path(__file__).resolve().parent.parent
app = FastAPI(
    title="AI Code Review Assistant",
    description="Hybrid static-analysis and LLM-assisted code review for Python.",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_credentials=False,
    allow_methods=["*"], allow_headers=["*"],
)
app.include_router(review_router, prefix="/api")

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "AI Code Review Assistant"}

@app.get("/")
def index():
    return FileResponse(ROOT / "frontend" / "index.html")

app.mount("/static", StaticFiles(directory=ROOT / "frontend"), name="static")
