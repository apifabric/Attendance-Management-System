# coding: utf-8
from sqlalchemy import DECIMAL, DateTime  # API Logic Server GenAI assist
from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

########################################################################################################################
# Classes describing database for SqlAlchemy ORM, initially created by schema introspection.
#
# Alter this file per your database maintenance policy
#    See https://apilogicserver.github.io/Docs/Project-Rebuild/#rebuilding
#
# Created:  October 08, 2025 16:24:41
# Database: sqlite:////tmp/tmp.gxrT3Nk8bY-01K72A4BJ99GK3HC2V4WKS8Z0Y/Attendance_Management_System/database/db.sqlite
# Dialect:  sqlite
#
# mypy: ignore-errors
########################################################################################################################
 
from database.system.SAFRSBaseX import SAFRSBaseX, TestBase
from flask_login import UserMixin
import safrs, flask_sqlalchemy, os
from safrs import jsonapi_attr
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped
from sqlalchemy.sql.sqltypes import NullType
from typing import List

db = SQLAlchemy() 
Base = declarative_base()  # type: flask_sqlalchemy.model.DefaultMeta
metadata = Base.metadata

#NullType = db.String  # datatype fixup
#TIMESTAMP= db.TIMESTAMP

from sqlalchemy.dialects.sqlite import *

if os.getenv('APILOGICPROJECT_NO_FLASK') is None or os.getenv('APILOGICPROJECT_NO_FLASK') == 'None':
    Base = SAFRSBaseX   # enables rules to be used outside of Flask, e.g., test data loading
else:
    Base = TestBase     # ensure proper types, so rules work for data loading
    print('*** Models.py Using TestBase ***')



class Class(Base):  # type: ignore
    """
    description: Stores information about classes or departments.
    """
    __tablename__ = 'class'
    _s_collection_name = 'Class'  # type: ignore

    Id = Column(Integer, primary_key=True)
    Name = Column(String)
    Code = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)
    SectionList : Mapped[List["Section"]] = relationship(back_populates="Class")



class Policy(Base):  # type: ignore
    """
    description: Defines various policies related to attendance and corrections.
    """
    __tablename__ = 'policy'
    _s_collection_name = 'Policy'  # type: ignore

    Id = Column(Integer, primary_key=True)
    Name = Column(String)
    Description = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)



class Report(Base):  # type: ignore
    """
    description: Stores generated reports for attendance.
    """
    __tablename__ = 'report'
    _s_collection_name = 'Report'  # type: ignore

    Id = Column(Integer, primary_key=True)
    Title = Column(String)
    GeneratedDate = Column(Date)
    Type = Column(String)
    Content = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)



class Role(Base):  # type: ignore
    """
    description: Defines roles like Admin, Teacher, Student, etc.
    """
    __tablename__ = 'role'
    _s_collection_name = 'Role'  # type: ignore

    Id = Column(Integer, primary_key=True)
    Name = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)
    UserRoleList : Mapped[List["UserRole"]] = relationship(back_populates="Role")



class UserType(Base):  # type: ignore
    """
    description: Stores different user types such as Admin, Teacher, Student, etc.
    """
    __tablename__ = 'user_type'
    _s_collection_name = 'UserType'  # type: ignore

    Id = Column(Integer, primary_key=True)
    Name = Column(String)

    # parent relationships (access parent)

    # child relationships (access children)
    UserList : Mapped[List["User"]] = relationship(back_populates="UserType")



class Section(Base):  # type: ignore
    """
    description: Represents sections within a class.
    """
    __tablename__ = 'section'
    _s_collection_name = 'Section'  # type: ignore

    Id = Column(Integer, primary_key=True)
    Name = Column(String)
    ClassId = Column(ForeignKey('class.Id'))

    # parent relationships (access parent)
    Class : Mapped["Class"] = relationship(back_populates=("SectionList"))

    # child relationships (access children)
    AttendanceRecordList : Mapped[List["AttendanceRecord"]] = relationship(back_populates="Section")



class User(Base):  # type: ignore
    """
    description: Stores user data including credentials and type association.
    """
    __tablename__ = 'user'
    _s_collection_name = 'User'  # type: ignore

    Id = Column(Integer, primary_key=True)
    Username = Column(String)
    Password = Column(String)
    Email = Column(String)
    UserTypeId = Column(ForeignKey('user_type.Id'))

    # parent relationships (access parent)
    UserType : Mapped["UserType"] = relationship(back_populates=("UserList"))

    # child relationships (access children)
    AttendanceRecordList : Mapped[List["AttendanceRecord"]] = relationship(back_populates="User")
    LeaveRequestList : Mapped[List["LeaveRequest"]] = relationship(back_populates="User")
    NotificationList : Mapped[List["Notification"]] = relationship(back_populates="User")
    UserRoleList : Mapped[List["UserRole"]] = relationship(back_populates="User")



class AttendanceRecord(Base):  # type: ignore
    """
    description: Records attendance for users on given dates and sections.
    """
    __tablename__ = 'attendance_record'
    _s_collection_name = 'AttendanceRecord'  # type: ignore

    Id = Column(Integer, primary_key=True)
    Date = Column(Date)
    UserId = Column(ForeignKey('user.Id'))
    SectionId = Column(ForeignKey('section.Id'))
    Status = Column(String)

    # parent relationships (access parent)
    Section : Mapped["Section"] = relationship(back_populates=("AttendanceRecordList"))
    User : Mapped["User"] = relationship(back_populates=("AttendanceRecordList"))

    # child relationships (access children)
    CorrectionRequestList : Mapped[List["CorrectionRequest"]] = relationship(back_populates="AttendanceRecord")



class LeaveRequest(Base):  # type: ignore
    """
    description: Manages leave requests from users.
    """
    __tablename__ = 'leave_request'
    _s_collection_name = 'LeaveRequest'  # type: ignore

    Id = Column(Integer, primary_key=True)
    UserId = Column(ForeignKey('user.Id'))
    StartDate = Column(Date)
    EndDate = Column(Date)
    Type = Column(String)
    Status = Column(String)

    # parent relationships (access parent)
    User : Mapped["User"] = relationship(back_populates=("LeaveRequestList"))

    # child relationships (access children)



class Notification(Base):  # type: ignore
    """
    description: Stores notifications to be sent to users.
    """
    __tablename__ = 'notification'
    _s_collection_name = 'Notification'  # type: ignore

    Id = Column(Integer, primary_key=True)
    UserId = Column(ForeignKey('user.Id'))
    Message = Column(String)
    Date = Column(Date)
    Status = Column(String)

    # parent relationships (access parent)
    User : Mapped["User"] = relationship(back_populates=("NotificationList"))

    # child relationships (access children)



class UserRole(Base):  # type: ignore
    """
    description: Relation between users and their roles.
    """
    __tablename__ = 'user_role'
    _s_collection_name = 'UserRole'  # type: ignore

    Id = Column(Integer, primary_key=True)
    UserId = Column(ForeignKey('user.Id'))
    RoleId = Column(ForeignKey('role.Id'))

    # parent relationships (access parent)
    Role : Mapped["Role"] = relationship(back_populates=("UserRoleList"))
    User : Mapped["User"] = relationship(back_populates=("UserRoleList"))

    # child relationships (access children)



class CorrectionRequest(Base):  # type: ignore
    """
    description: Manages requests for corrections to attendance records.
    """
    __tablename__ = 'correction_request'
    _s_collection_name = 'CorrectionRequest'  # type: ignore

    Id = Column(Integer, primary_key=True)
    AttendanceRecordId = Column(ForeignKey('attendance_record.Id'))
    RequestedStatus = Column(String)
    Justification = Column(String)
    Status = Column(String)

    # parent relationships (access parent)
    AttendanceRecord : Mapped["AttendanceRecord"] = relationship(back_populates=("CorrectionRequestList"))

    # child relationships (access children)
