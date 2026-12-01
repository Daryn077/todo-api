from fastapi import FastAPI, HTTPException
import bll

app = FastAPI()

@app.get("/tasks")
def get_tasks():
    return bll.list_tasks()

@app.get("/tasks/count")
def get_count():
    return {"count": bll.count_tasks()}

@app.post("/tasks")
def add_task(title: str):
    try:
        return {"added": bll.create_task(title)}
    except bll.EmptyTitleError:
        raise HTTPException(status_code=400, detail="Название не может быть пустым")