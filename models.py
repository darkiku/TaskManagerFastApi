from sqlalchemy import Column, Integer, String

from database import Base
class Task(Base):
    __tablename__ = 'task'
    id = Column(Integer, primary_key=True, autoincrement=True,index=True)
    name = Column(String,index=True)
    description = Column(String,index=True)
    status = Column(String,index=True)