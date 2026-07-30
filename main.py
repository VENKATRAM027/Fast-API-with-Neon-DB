from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def test():
    return {"Message" : "Hello, World!"}


@app.get("/venkat")
def test1():
    return "My Name is Venkat Ram and I am an Ai Engineer"


students = {1 : "akash",2 : "rohit",3 : "sachin"}

@app.get("/students")
def get_students():
    return students


@app.get("/students/{stud_id}")
def student_search(stud_id:int):
    return {"id" : stud_id, "name" : students[stud_id]}


@app.get("/add_student")
def add_student(stud_id:int,name:str):
    students[stud_id] = name
    return students


@app.post("/add_student_diff")
def add_student_diff():
    students['new_id'] = "new_name"
    return students

from pydantic import BaseModel

class newdata(BaseModel):
    stud_id : int
    name : str

@app.post("/add_student_new_value")
def add_student_new_value(newdata:newdata):
    students[newdata.stud_id] = newdata.name
    return students