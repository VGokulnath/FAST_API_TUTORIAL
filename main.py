from fastapi import FastAPI


app = FastAPI()


@app.get('/blog/{id}')
def index(id :int):
    return {'data' : id}

