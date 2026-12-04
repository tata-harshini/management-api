
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Student Management API")

# Temporary student storage
students = {
    1: {"id": 1, "name": "Rahul", "course": "Python"},
    2: {"id": 2, "name": "Priya", "course": "Java"}
}

# Request data structure
class Student(BaseModel):
    name: str
    course: str


@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


@app.get("/students")
def get_students():
    return list(students.values())


@app.post("/students")
def add_student(student: Student):
    new_id = max(students.keys(), default=0) + 1

    students[new_id] = {
        "id": new_id,
        "name": student.name,
        "course": student.course
    }

    return students[new_id]


@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    return students[student_id]


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    del students[student_id]

    return {"message": "Student deleted successfully"}
