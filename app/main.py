from fastapi import FastAPI

app = FastAPI(title="HOODHAUS Store API")

# The six collections from the HOODHAUS brief; products come in a later day.
CATEGORIES = [
    "Essential",
    "Oversized",
    "Heavyweight",
    "Graphic",
    "Zip-Up",
    "Signature",
]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def root():
    return {
        "name": "HOODHAUS Store API",
        "message": "Practice store API. No real orders or payments.",
    }


@app.get("/categories")
def categories():
    return {"categories": CATEGORIES}
