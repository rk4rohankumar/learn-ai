from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import config
from arrodes import router as arrodes_router

app = FastAPI(title="Arrodes portfolio guide")
app.include_router(arrodes_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ALLOWED_ORIGINS,
    allow_credentials=False,
    allow_methods=["POST", "OPTIONS"],
    allow_headers=["Content-Type"],
)


@app.get("/health")
def health():
    return {"status": "ok"}
