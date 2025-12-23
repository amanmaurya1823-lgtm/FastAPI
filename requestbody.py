from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

class student(BaseModel):
    std_id: int
    std_name:str
    ditail: Optional[str]

app = FastAPI()


@app.post("/std")
def ditail(blog:student):
    return {f"{blog.std_id}"}


