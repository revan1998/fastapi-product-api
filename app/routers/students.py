from fastapi import APIRouter,Depends
from app.dependencies import get_current_user
router=APIRouter(dependencies=[Depends(get_current_user)])

@router.get("/students")
def get_students():
    return {"message": "All students"}

@router.get("/students/{student_id}")
def get_students_id(student_id:int):
    return {
        "student_id":student_id
    }

@router.post("/students")
def create_student():
    return {"message": "Student created"}