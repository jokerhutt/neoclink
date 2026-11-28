
from uuid import UUID
from fastapi import FastAPI

app = FastAPI()

@app.get("/juul/{user_id}")
def read_juul_status(user_id: int):


