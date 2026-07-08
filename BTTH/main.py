from database import *
from model import *
from Schema import *
from service import *
from fastapi import FastAPI,status,HTTPException,Depends
app = FastAPI()
Base.metadata.create_all(bind=engine)
@app.post('/Course',response_model=CreateCourseRespones,status_code=status.HTTP_201_CREATED)
def Create_course(new_course:CreateCourse,db:Session=Depends(get_db)):
    new_course_info = Create_new_course(new_course=new_course,db=db)
    return {'message':'Add new course complete','data':new_course_info}
@app.get('/Course/respones',response_model=CourseRespones)
async def Respone_course(db:Session=Depends(get_db)):
    list_course = ResponeCourse(db=db)
    return {'message':'list course','data':list_course}
@app.delete('/Course/delete/{course_id}')
async def Delete_courses(course_id:int,db:Session=Depends(get_db)):
    find_delete_course = Delete_course(course_id=course_id,db=db)
    if find_delete_course == True:
        return {'message':'Delete completed'}
    return {'message':'Id not found'}