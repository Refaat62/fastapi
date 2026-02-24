from fastapi import FastAPI ,Query
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Student(BaseModel):
    id: int
    name: str
    grade: int

#قائمه لتخزين البيانات في الذاكره
students = [
    Student(id=1,name="Ahmed Refaat",grade=4),
    Student(id=2,name="Amr Ragab",grade=5),
    Student(id=3,name="Mohamed Fakhar",grade=3),
    Student(id=4,name="Ezz Adel",grade=4),
    Student(id=5,name="karian ABd",grade=4),
]

# New endpoint 
# قراءة جميع العناصر

@app.get("/students/")
def read_student():
    return students

@app.post("/students")
def create_student(New_Student : Student):
    students.append(New_Student)
    return New_Student

@app.put("/students/{student_id}")
def update_student(student_id:int , update_student: Student):
    for index, student in enumerate(students):
        if student.id == student_id:
            students[index]=update_student
            return update_student
    return {"Error":"Student Not Define"}

@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    for index, student in enumerate(students):
        if student.id == student_id:
            del students[index]
            return {"message":"Student delete"}

    return {"Error":"Student Not Define"}
