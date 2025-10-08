# using resolved_model self.resolved_model FIXME
# created from response, to create create_db_models.sqlite, with test data
#    that is used to create project
# should run without error in manager 
#    if not, check for decimal, indent, or import issues

import decimal
import logging
import sqlalchemy
from sqlalchemy.sql import func 
from decimal import Decimal
from logic_bank.logic_bank import Rule
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, Date, DateTime, Numeric, Boolean, Text, DECIMAL
from sqlalchemy.types import *
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from datetime import date   
from datetime import datetime
from typing import List


logging.getLogger('sqlalchemy.engine.Engine').disabled = True  # remove for additional logging

Base = declarative_base()  # from system/genai/create_db_models_inserts/create_db_models_prefix.py


from sqlalchemy.dialects.sqlite import *

class UserType(Base):
    """description: Stores different user types such as Admin, Teacher, Student, etc."""
    __tablename__ = 'user_type'
    Id = Column(Integer, primary_key=True)
    Name = Column(String)

class User(Base):
    """description: Stores user data including credentials and type association."""
    __tablename__ = 'user'
    Id = Column(Integer, primary_key=True)
    Username = Column(String)
    Password = Column(String)
    Email = Column(String)
    UserTypeId = Column(Integer, ForeignKey('user_type.Id'))

class Class(Base):
    """description: Stores information about classes or departments."""
    __tablename__ = 'class'
    Id = Column(Integer, primary_key=True)
    Name = Column(String)
    Code = Column(String)

class Section(Base):
    """description: Represents sections within a class."""
    __tablename__ = 'section'
    Id = Column(Integer, primary_key=True)
    Name = Column(String)
    ClassId = Column(Integer, ForeignKey('class.Id'))

class AttendanceRecord(Base):
    """description: Records attendance for users on given dates and sections."""
    __tablename__ = 'attendance_record'
    Id = Column(Integer, primary_key=True)
    Date = Column(Date)
    UserId = Column(Integer, ForeignKey('user.Id'))
    SectionId = Column(Integer, ForeignKey('section.Id'))
    Status = Column(String)

class LeaveRequest(Base):
    """description: Manages leave requests from users."""
    __tablename__ = 'leave_request'
    Id = Column(Integer, primary_key=True)
    UserId = Column(Integer, ForeignKey('user.Id'))
    StartDate = Column(Date)
    EndDate = Column(Date)
    Type = Column(String)
    Status = Column(String)

class CorrectionRequest(Base):
    """description: Manages requests for corrections to attendance records."""
    __tablename__ = 'correction_request'
    Id = Column(Integer, primary_key=True)
    AttendanceRecordId = Column(Integer, ForeignKey('attendance_record.Id'))
    RequestedStatus = Column(String)
    Justification = Column(String)
    Status = Column(String)

class Notification(Base):
    """description: Stores notifications to be sent to users."""
    __tablename__ = 'notification'
    Id = Column(Integer, primary_key=True)
    UserId = Column(Integer, ForeignKey('user.Id'))
    Message = Column(String)
    Date = Column(Date)
    Status = Column(String)

class Report(Base):
    """description: Stores generated reports for attendance."""
    __tablename__ = 'report'
    Id = Column(Integer, primary_key=True)
    Title = Column(String)
    GeneratedDate = Column(Date)
    Type = Column(String)
    Content = Column(String)

class Policy(Base):
    """description: Defines various policies related to attendance and corrections."""
    __tablename__ = 'policy'
    Id = Column(Integer, primary_key=True)
    Name = Column(String)
    Description = Column(String)

class Role(Base):
    """description: Defines roles like Admin, Teacher, Student, etc."""
    __tablename__ = 'role'
    Id = Column(Integer, primary_key=True)
    Name = Column(String)

class UserRole(Base):
    """description: Relation between users and their roles."""
    __tablename__ = 'user_role'
    Id = Column(Integer, primary_key=True)
    UserId = Column(Integer, ForeignKey('user.Id'))
    RoleId = Column(Integer, ForeignKey('role.Id'))


# end of model classes


try:
    
    
    # ALS/GenAI: Create an SQLite database
    import os
    mgr_db_loc = True
    if mgr_db_loc:
        print(f'creating in manager: sqlite:///system/genai/temp/create_db_models.sqlite')
        engine = create_engine('sqlite:///system/genai/temp/create_db_models.sqlite')
    else:
        current_file_path = os.path.dirname(__file__)
        print(f'creating at current_file_path: {current_file_path}')
        engine = create_engine(f'sqlite:///{current_file_path}/create_db_models.sqlite')
    Base.metadata.create_all(engine)
    
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # ALS/GenAI: Prepare for sample data
    
    
    session.commit()
    user_type_admin = UserType(Name="Admin")
    user_type_teacher = UserType(Name="Teacher")
    user_type_student = UserType(Name="Student")
    user_type_employee = UserType(Name="Employee")
    user_1 = User(Username="admin1", Password="pass123", Email="admin1@example.com", UserTypeId=1)
    user_2 = User(Username="teacher1", Password="pass123", Email="teacher1@example.com", UserTypeId=2)
    user_3 = User(Username="student1", Password="pass123", Email="student1@example.com", UserTypeId=3)
    user_4 = User(Username="student2", Password="pass123", Email="student2@example.com", UserTypeId=3)
    class_1 = Class(Name="Math", Code="MATH101")
    class_2 = Class(Name="Science", Code="SCI102")
    section_1 = Section(Name="A", ClassId=1)
    section_2 = Section(Name="B", ClassId=1)
    attendance_record_1 = AttendanceRecord(Date=date(2023, 10, 10), UserId=3, SectionId=1, Status="Present")
    attendance_record_2 = AttendanceRecord(Date=date(2023, 10, 11), UserId=4, SectionId=2, Status="Absent")
    attendance_record_3 = AttendanceRecord(Date=date(2023, 10, 10), UserId=3, SectionId=1, Status="Late")
    attendance_record_4 = AttendanceRecord(Date=date(2023, 10, 11), UserId=3, SectionId=2, Status="Excused")
    leave_request_1 = LeaveRequest(UserId=3, StartDate=date(2023, 10, 5), EndDate=date(2023, 10, 6), Type="Sick", Status="Pending")
    leave_request_2 = LeaveRequest(UserId=3, StartDate=date(2023, 10, 12), EndDate=date(2023, 10, 13), Type="Personal", Status="Approved")
    
    
    
    session.add_all([user_type_admin, user_type_teacher, user_type_student, user_type_employee, user_1, user_2, user_3, user_4, class_1, class_2, section_1, section_2, attendance_record_1, attendance_record_2, attendance_record_3, attendance_record_4, leave_request_1, leave_request_2])
    session.commit()
    # end of test data
    
    
except Exception as exc:
    print(f'Test Data Error: {exc}')
