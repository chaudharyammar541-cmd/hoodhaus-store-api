from fastapi import FastAPI

app = FastAPI(title="HOODHAUS Store API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def root():
    return {
        "name": "HOODHAUS Store API",
        "message": "Practice store API. No real orders or payments.",
    }
