from sqlalchemy.orm import Session
from app.models.models import Department, Employee, Device, Project
from app.schemas import schemas

def get_all_departments(db: Session):
    return db.query(Department).all()

def create_department(db: Session, department: schemas.DepartmentCreate):
    db_dept = Department(name=department.name)
    db.add(db_dept)
    db.commit()
    db.refresh(db_dept)
    return db_dept

def get_all_employees(db: Session):
    return db.query(Employee).all()

def get_employee_by_id(db: Session, employee_id: int):
    return db.query(Employee).filter(Employee.id == employee_id).first()

def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = Employee(name=employee.name, department_id=employee.department_id)
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

def create_device(db: Session, device: schemas.DeviceCreate):
    # Kiểm tra xem nhân viên đã có thiết bị chưa để bảo vệ quan hệ 1-1
    existing_device = db.query(Device).filter(Device.employee_id == device.employee_id).first()
    if existing_device:
        raise ValueError("Nhân viên đã được cấp phát thiết bị làm việc (Quan hệ 1-1)!")
        
    db_device = Device(serial_number=device.serial_number, employee_id=device.employee_id)
    db.add(db_device)
    db.commit()
    db.refresh(db_device)
    return db_device

def get_all_projects(db: Session):
    return db.query(Project).all()

def create_project(db: Session, project: schemas.ProjectCreate):
    db_project = Project(title=project.title)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

def assign_project_to_employee(db: Session, employee_id: int, project_id: int):
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    project = db.query(Project).filter(Project.id == project_id).first()
    if not employee or not project:
        return None
    if project not in employee.projects:
        employee.projects.append(project)
        db.commit()
        db.refresh(employee)
    return employee
