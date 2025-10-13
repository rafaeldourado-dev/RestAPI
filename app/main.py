from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    '''Rota raiz, Hello World'''
    return {"mensage":"Hello World!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host='0.0.0.0', port=3000, reload=True)
