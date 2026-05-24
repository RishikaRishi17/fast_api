from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel


app = FastAPI()


#Get Methods - Create a route and return data
@app.get("/")
def read_root():
    return {"message": "Hello Welcome all"}


@app.get("/greet")
def greetings():
    return {"message": "Hello, good morning"}


@app.get("/greet/{name}")
def greet_name(name: str, age: Optional[int] = None):
    return {"message": f'Hello {name}, you are {age} years old!'}


@app.get("/greet/")  # http://127.0.0.1:8000/greet/?name=Rishi&age=26
def greet_query_param(name: Optional[str] = None, age: Optional[int] = None):
    return {"message": f'Hello {name}, you are {age} years old!'}


#Post Methods - Send or receive data

class Student(BaseModel):
    name: str
    age: int
    roll: int

@app.post("/create_student")

def creat_student(student:Student):
    return{
        "name": student.name,
        "age": student.age,
        "roll": student.roll

    }
    