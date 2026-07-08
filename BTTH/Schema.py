from pydantic import BaseModel,ConfigDict
class CreateCourse(BaseModel):
    title:str
    subject: str
    document_type : str
    file_url : str
class CourseRespones(BaseModel):
    id : int
    title:str
    subject: str
    document_type : str
    file_url : str

    model_config=ConfigDict(from_attributes=True)
class CreateCourseRespones(BaseModel):
    message:str
    data: list[CreateCourse]
class CourseRespones(BaseModel):
    message:str
    data: list[CourseRespones]

