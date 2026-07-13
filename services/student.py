from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.student import Student
from app.schemas.student import StudentCreate


def get_students(db: Session):
    return db.query(Student).all()


def get_student(student_id: int, db: Session):
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


def create_student(student: StudentCreate, db: Session):

    new_student = Student(
        full_name=student.full_name,
        email=student.email,
        major=student.major,
        gpa=student.gpa
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


def update_student(
    student_id: int,
    student: StudentCreate,
    db: Session
):

    update_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not update_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    update_student.full_name = student.full_name
    update_student.email = student.email
    update_student.major = student.major
    update_student.gpa = student.gpa

    db.commit()
    db.refresh(update_student)

    return update_student


def delete_student(student_id: int, db: Session):

    delete_student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not delete_student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(delete_student)
    db.commit()

    return {"message": "Delete successfully"}