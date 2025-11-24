from fastapi import FastAPI
from alg import mergesort
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello WORLD!"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

def sort_conventions_by_distance(conventions):
    return mergesort(conventions, key=lambda x: x.get('distance', float('inf')))