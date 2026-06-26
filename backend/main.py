import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.v1.routes import voice, memory, tools
from database.connection import init_db

app = FastAPI(title="JARVIS AI", version="2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(voice.router, prefix="/api/v1")
app.include_router(memory.router, prefix="/api/v1")
app.include_router(tools.router, prefix="/api/v1")

@app.on_event("startup")
async def startup():
    await init_db()
    print("✅ JARVIS backend started")
    print("✅ NeonDB connected")

@app.get("/health")
async def health():
    return {"status": "online", "version": "2.0"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, ws_ping_interval=20)
