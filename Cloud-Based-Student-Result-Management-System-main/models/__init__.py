"""Models package"""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User
from .student import Student
from .subject import Subject
from .marks import Marks
from .result import Result

__all__ = ['db', 'User', 'Student', 'Subject', 'Marks', 'Result']
