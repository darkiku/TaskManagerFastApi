
from sqlalchemy.orm import Session
import schema
import models


def create_task(db: Session, task: schema.TaskCreate):
    db_task = models.Task(name=task.name, description=task.description, status=task.status)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task
def delete_task(db:Session, task_id:int):
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if db_task:
        db.delete(db_task)
        db.commit()
        return True
    return False
def update_task(db:Session, task_id:int, task: schema.Task):
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if db_task:
        db_task.name = task.name if task.name else db_task.name
        db_task.description = task.description if task.description else db_task.description
        db_task.status = task.status if task.status else db_task.status
        db.commit()
        db.refresh(db_task)
        return True
    return False

def get_task(db:Session, task_id:int):
    db_task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if db_task is None:
        return False
    return db_task
def get_all_tasks(db:Session):
    db_tasks = db.query(models.Task).all()
    return db_tasks