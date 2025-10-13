from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
    
@app.get("/")
def root():
    '''Rota raiz'''
    return {"mensage":"Hello, World"}


if __name__ == "__main__":
    import uvicorn 