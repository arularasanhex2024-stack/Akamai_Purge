from fastapi import FastAPI
from app.routes import purge

app = FastAPI(title="Akamai Purge-as-Code API")
app.include_router(purge.router)
