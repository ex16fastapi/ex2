from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

# 1. Bảng trung gian cho quan hệ Nhiều - Nhiều (Employee - Project)
employee_project = Table(
    "employee_project", 
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)

# 2. Khai báo các Model
class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    # SỬA LỖI 1-N: back_populates trỏ về thuộc tính relationship 'department' thay vì column 'department_id'
    employees = relationship("Employee", back_populates="department")


class Employee(Base):
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    
    # Thiết lập khóa ngoại trỏ về Department
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="employees")
    
    # SỬA LỖI 1-1: Thêm uselist=False để đảm bảo trả về 1 Device duy nhất thay vì 1 list
    device = relationship("Device", back_populates="employee", uselist=False)
    
    # SỬA LỖI N-N: Thêm tham số secondary chỉ định bảng trung gian employee_project
    projects = relationship("Project", secondary=employee_project, back_populates="employees")


class Device(Base):
    __tablename__ = "devices"
    
    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String(50), unique=True, nullable=False)
    
    # SỬA LỖI 1-1: Thêm ràng buộc unique=True cho khóa ngoại employee_id để đảm bảo tính toàn vẹn 1-1 ở tầng DB
    employee_id = Column(Integer, ForeignKey("employees.id"), unique=True)
    employee = relationship("Employee", back_populates="device")


class Project(Base):
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    
    # SỬA LỖI N-N: Thêm tham số secondary chỉ định bảng trung gian employee_project
    employees = relationship("Employee", secondary=employee_project, back_populates="projects")
