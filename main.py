from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def hello_world(q, a, sort=False):
    return "{}, {}".format(q,a)


@app.get("/{username}/ordini/{order}")
def hello_world(username: str, order: int):
    return f"Ciao {username}, ecco il tuo ordine {order}"
