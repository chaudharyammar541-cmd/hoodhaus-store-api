from fastapi import FastAPI

app = FastAPI(title="HOODHAUS Store API")


@app.get("/health")
def health():
    return {"status": "ok"}
