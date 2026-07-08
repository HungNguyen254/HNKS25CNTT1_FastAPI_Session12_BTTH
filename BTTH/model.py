from database import Base
from sqlalchemy import String,Integer,Column
class CourseModel(Base):
    __tablename__ = 'Course'
    id = Column(Integer,primary_key=True,autoincrement=True)
    title = Column(String(50),nullable=False)
    subject = Column(String(50),nullable=False)
    document_type = Column(String(50),nullable=False)
    file_url = Column(String(50),nullable=False)