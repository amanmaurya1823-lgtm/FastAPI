from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"student": "Hello, World!"}

@app.get("/student/{Std_id}")
def about(Std_id: int):
    return{
        "name": Std_id,
    }

@app.get("/student/{Std_id}/detail")
def about():
    return{
        "grade":"A"
    }

# @app.get('/')