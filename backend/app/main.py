from fastapi import FastAPI

app = FastAPI(title="Mon Projet FastAPI", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Serveur FastAPI opérationnel 🚀"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
