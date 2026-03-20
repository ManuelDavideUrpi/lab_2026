from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello_world():
    return '<html><h1>Hello World!</h1></html>'


