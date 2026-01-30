from database.database import Base
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship


class Task(Base):
    __tablename__ = 'task'
    id = Column(Integer, primary_key=True)
    description = Column(String)
    task = Column(String)
    done = Column(Boolean)
    user_id = Column(Integer, ForeignKey("user.id"))

    owner = relationship("User", back_populates="tasks")

class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    password = Column(String)
    email = Column(String, unique=True)

    tasks = relationship("Task", back_populates="owner")
