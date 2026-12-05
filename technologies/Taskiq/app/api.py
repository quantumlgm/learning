

from fastapi import FastAPI, status


app = FastAPI()


@app.post("/orders", status_code=status.HTTP_201_CREATED)
async def create_order():
    return {
        "order_id": 1, 
        "task_id": ...
    }

