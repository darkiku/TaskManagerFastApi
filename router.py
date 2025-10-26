from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import schema
import crud
import database



router = APIRouter()

@router.get('/tasks/{task_id}',response_model=list[schema.Task])
def get_tasks(db: Session = Depends(database.get_db)):
    return crud.get_all_tasks(db=db)
@router.post("/tasks",response_model=schema.Task)
def create_task(task: schema.TaskCreate,db: Session = Depends(database.get_db)):
    return crud.create_task(db=db,task=task)
@router.put("/tasks{task_id}",response_model=schema.Task)
def update_task(task_id:int, task: schema.Task,db: Session = Depends(database.get_db)):
    return crud.update_task(db=db,task=task,task_id=task_id)
@router.delete("/tasks/{task_id}",response_model=schema.Task)
def delete_task(task_id: int,db: Session = Depends(database.get_db)):
    return crud.delete_task(db=db,task_id=task_id)

