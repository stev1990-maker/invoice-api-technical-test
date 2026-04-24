from fastapi import FastAPI
from .database import Base, engine
from .routers.invoices import router as invoices_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Invoice API - Technical Test",
    description="REST API developed in Python with FastAPI to register and search invoices.",
    version="1.0.0",
)

app.include_router(invoices_router)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
