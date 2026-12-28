from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException
from src.user.models import UserModel

def create_task(body: TaskSchema, db: Session, user: UserModel):
    data = body.model_dump()
    new_task = TaskModel(title = data["title"], 
                         description = data["description"], 
                         is_completed = data["is_completed"],
                         user_id = user.id
                         )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    #return { "status" :  "Task created successfully", "data" : new_task }
    return new_task #improved version of above line, as we don't need to return created task data, just return new_task

def get_tasks(db: Session, user:UserModel):
    #tasks = db.query(TaskModel).all() #will return list of all tasks/objects in the database
    tasks = db.query(TaskModel).filter(TaskModel.user_id == user.id).all()
    #return { "status" :  "Tasks fetched successfully", "data" : tasks }
    return tasks #improved version of above line, as we don't need to return all tasks data, just return tasks

def get_one_task(task_id: int, db:Session):
    one_task = db.query(TaskModel).get(task_id)
    if not one_task:
        #return HTTPException(404, detail=f"Task with id {task_id} not found") //here return will show 200 status code with error code 404
        raise HTTPException(404, detail=f"Task with id {task_id} not found") #this will show 404 status code & error message 
    #return { "status" :  "Task fetched successfully", "data" : one_task }
    return one_task 

def update_task(task_id: int,body: TaskSchema, db: Session, user: UserModel):
    one_task:TaskModel = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail=f"Task with id {task_id} not found")
    
    '''one_task.title = body.title
    one_task.description = body.description
    one_task.is_completed = body.is_completed
    '''
    if one_task.user_id != user.id:
        raise HTTPException(401, detail="You are not allowed to update this task")

    body = body.model_dump()
    for field, value in body.items():
        setattr(one_task, field, value)

    db.add(one_task)
    db.commit()
    db.refresh(one_task)
    #return {"status" : "Task updated successfully", "data" : one_task}
    return one_task

def delete_task(task_id:int, db: Session, user: UserModel):
    one_task:TaskModel = db.query(TaskModel).get(task_id)
    if not one_task:
        raise HTTPException(404, detail=f"Task with id {task_id} not found")

    if one_task.user_id != user.id:
        raise HTTPException(401, detail="You are not allowed to delete this task")

    db.delete(one_task)
    db.commit()

    #return {"status" : "Task deleted successfully", "data" : one_task}
    return None #improved version of above line, as we don't need to return deleted task data, just return None