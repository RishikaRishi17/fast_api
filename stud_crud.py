from fastapi import FastAPI, status
from pydantic import BaseModel
from fastapi.exceptions import HTTPException

app = FastAPI()

students = [
    {
        "id": 1,
        "name": "Malu",
        "subject": "maths",
        "grade":  "A"
    },
    {
        "id": 2,
        "name": "Malu2",
        "subject": "maths",
        "grade":  "B"
    },
    {
        "id": 3,
        "name": "Malu3",
        "subject": "maths",
        "grade":  "C"
    }
]


@app.get('/')
def get_stud():
    return students


@app.get('/stud_details/{stud_id}')
def get_stud_details(stud_id: int):
    for student in students:
        if student['id'] == stud_id:
            return student

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Student not found")


class UpdateStudent(BaseModel):
    name: str
    subject: str
    grade: str


@app.put('/student_update/{stud_id}')
def updatestudent(stud_id: int, update_stud: UpdateStudent):
    for student in students:
        if student['id'] == stud_id:
            student['name'] = update_stud.name
            student['subject'] = update_stud.subject
            student['grade'] = update_stud.grade
            return student
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Student not found")


class CreateStudent(BaseModel):
    id: int
    name: str
    subject: str
    grade: str


@app.post('/student_create')
def create_student(create_stud: CreateStudent):
    new_stud = create_stud.model_dump()
    students.append(new_stud)
    return new_stud


@app.delete('/delete_student/{stud_id}')
def delete_student(stud_id: int):
    for student in students:
        if student['id'] == stud_id:
            students.remove(student)
            return {"message": "student removed"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Book not founds")
