from database import *
from model import *
from Schema import *
from sqlalchemy.orm import Session
def Create_new_course(new_course : CreateCourse,db:Session):
    new_course_info = CourseModel(
        title = new_course.title,
        subject = new_course.subject,
        document_type = new_course.document_type,
        file_url = new_course.file_url

    )
    db.add(new_course_info)
    db.commit()
    db.refresh(new_course_info)
    return [new_course_info]
def ResponeCourse(db:Session):
    list_course = db.query(CourseModel).all()
    return list_course
def Delete_course(course_id:int,db:Session):
    find_delete_course = db.query(CourseModel).filter(CourseModel.id == course_id).first()
    if find_delete_course:
        db.delete(find_delete_course)
        db.commit()
        return True
    return False