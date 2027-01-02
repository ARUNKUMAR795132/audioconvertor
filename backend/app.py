from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pathlib import Path
from backend.db import init_db
from backend import words, audio, transliterate

app = FastAPI(title="Manipuri Word-Audio API", version="0.2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()
    Path("data/audio").mkdir(parents=True, exist_ok=True)

app.include_router(words.router, prefix="/api/words", tags=["words"])
app.include_router(audio.router, prefix="/api/audio", tags=["audio"])
app.include_router(transliterate.router, prefix="/api/transliterate", tags=["transliterate"])

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "manipuri-word-audio"}

audio_path = Path("data/audio")
if audio_path.exists():
    app.mount("/audio", StaticFiles(directory=str(audio_path)), name="audio")
