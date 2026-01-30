from fastapi import APIRouter, Depends, HTTPException, status
from model.models import Task
from schema import schema
from database import database
from sqlalchemy.orm import Session
from routers import dependencies


router = APIRouter(
    prefix="/task",
    tags=["task"]
)

@router.post("", status_code=status.HTTP_201_CREATED)
def create_task(request: schema.TaskCreate, db: Session = Depends(database.get_db), current_user: schema.UserRead = Depends(dependencies.get_current_user)):
    new_task = Task(
        task=request.task,
        description=request.description,
        done=False,
        user_id=current_user.id
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@router.get("/tasks", status_code=status.HTTP_200_OK)
def read_tasks(db: Session = Depends(database.get_db), current_user: schema.UserRead = Depends(dependencies.get_current_user)):
    tasks = db.query(Task).filter(Task.user_id == current_user.id).all()
    return tasks

@router.get("/tasks/{task_id}", status_code=status.HTTP_200_OK)
def read_task(task_id: int, db: Session = Depends(database.get_db), current_user: schema.UserRead = Depends(dependencies.get_current_user)):
    task = db.query(Task).filter(Task.id == task_id, Task.user_id == current_user.id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Task not found")
    return task

@router.patch(
    "/tasks/{task_id}/done",
    response_model=schema.TaskUpdateResponse,
    status_code=status.HTTP_202_ACCEPTED
)
def mark_task_done(
    task_id: int,
    db: Session = Depends(database.get_db),
    current_user: schema.UserRead = Depends(dependencies.get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id, Task.user_id == current_user.id).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    task.done = True
    db.commit()
    db.refresh(task)

    return task





