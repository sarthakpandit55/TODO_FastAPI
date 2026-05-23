from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.todo_model import TODO
from database import get_db
from schema.task_schema import CreateTask, TaskResponse, UpdateTask
from typing import List


router = APIRouter()

# show tasks
@router.get("/tasks", response_model=List[TaskResponse])
def get_todos(db:Session = Depends(get_db)):
    return db.query(TODO).all()

# show the details of given task
@router.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db:Session = Depends(get_db)):
    task = db.query(TODO).filter(task_id == TODO.task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found. Please enter a valid task id.")
    return task


# create a new task
@router.post("/tasks", response_model=TaskResponse)
def create_task(task:CreateTask, db:Session = Depends(get_db)):
    new_task = TODO(task_id = task.task_id ,task_name = task.task_name, description = task.description, status = task.status)
    tasks = db.query(TODO).filter(task.task_id == TODO.task_id).first()
    if tasks:
        raise HTTPException(status_code=400, detail="Task already exists")

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

# update in todos
@router.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task:UpdateTask, db:Session = Depends(get_db)):
    db_task = db.query(TODO).filter(task_id == TODO.task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    updated_task = task.model_dump(exclude_unset=True)
    for field, value in updated_task.items():
        setattr(db_task, field, value)

    db.commit()
    db.refresh(db_task)
    return db_task

# delete todos
@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, db:Session = Depends(get_db)):
    db_task = db.query(TODO).filter(task_id == TODO.task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(db_task)
    db.commit()

    return {"message":"Task deleted successfully"}