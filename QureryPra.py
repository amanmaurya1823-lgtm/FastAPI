from fastapi import FastAPI
from typing import Optional

app = FastAPI()

@app.get('/blog')


def index(limit: int,relation: bool,sort: Optional[str]):
    
    if relation:
        return{"data":limit}
    else:
        return{"data":None}