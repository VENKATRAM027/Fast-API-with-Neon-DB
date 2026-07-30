from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()

db_url = "your neon db url"

class students(BaseModel):
    id :int
    name:str
    age : int


def get_connection_url():
    conn = psycopg2.connect(db_url,cursor_factory=RealDictCursor)
    return conn


def save_student_to_file(data):
    with open('students.txt' , "a") as f:
        f.write(f"{data['id']},{data['name']},{data['age']}\n")



@app.post("/students")
def create_student(stud:students):
    data = stud.dict()
    save_student_to_file(data)
    return {"message" : "student data saved successfully"}


@app.post("/students/db/insert")
def store_student_in_db(student:students):
    conn = get_connection_url()
    cursor = conn.cursor()
    insert_query = "INSERT INTO students (id,name,age) VALUES (%s, %s, %s)"
    cursor.execute(insert_query,(student.id,student.name,student.age))
    conn.commit()
    cursor.close()
    conn.close()
    return {"Message" : "student data successfully inserted to the database"}

