from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.router.kani.kani_group_Router import router as KaniGroupRouter
from app.database.connect import test_connection

app = FastAPI(
    title="Sweet Potato",
    version="0.0.1",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000"],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"],
)


@app.get("/")
def root():
    return "ok"


@app.get("/health")
def health():
    payload = {"api_status": "running", "kani_group_db": test_connection()}
    return JSONResponse(payload)


app.include_router(KaniGroupRouter)
