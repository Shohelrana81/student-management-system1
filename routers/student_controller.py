from fastapi import APIRouter, status
from schema import StudentCreate, StudentResponse, StudentUpdate
from service.student_service import StudentService

router=APIRouter(prefix="/student",tags=["student"])

@router.get("/student")
def get_all_students():
    service=StudentService()
    return service.get_student()



@router.post("/student", status_code=status.HTTP_201_CREATED)
def add_student(student_create: StudentCreate):
    service=StudentService()
    return service.add_student(student_create)

@router.patch(path="/student/{roll}", status_code=status.HTTP_202_ACCEPTED)
def update_student(roll:str,student_update: StudentUpdate):
    service=StudentService()
    return service.update_student(roll,student_update)