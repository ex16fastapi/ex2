from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import app.services.services as service
from app.schemas import schemas

router = APIRouter()

# --- Department Routes ---
@router.post("/departments", response_model=schemas.DepartmentResponse, tags=["Departments"])
def create_department(dept: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    return service.create_department(db, dept)

@router.get("/departments", response_model=schemas.DepartmentListResponse, tags=["Departments"])
def get_departments(db: Session = Depends(get_db)):
    departments = service.get_all_departments(db)
    return {"message": "Lấy danh sách phòng ban thành công", "data": departments}

# --- Employee Routes ---
@router.post("/employees", response_model=schemas.EmployeeResponse, tags=["Employees"])
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return service.create_employee(db, employee)

@router.get("/employees", response_model=schemas.EmployeeListResponse, tags=["Employees"])
def get_employees(db: Session = Depends(get_db)):
    employees = service.get_all_employees(db)
    return {"message": "Lấy danh sách nhân viên thành công", "data": employees}

@router.get("/employees/{employee_id}", response_model=schemas.EmployeeResponse, tags=["Employees"])
def get_employee_by_id(employee_id: int, db: Session = Depends(get_db)):
    employee = service.get_employee_by_id(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Không tìm thấy nhân viên!")
    return employee

# --- Device Routes ---
@router.post("/devices", response_model=schemas.DeviceResponse, tags=["Devices"])
def create_device(device: schemas.DeviceCreate, db: Session = Depends(get_db)):
    try:
        return service.create_device(db, device)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# --- Project Routes ---
@router.post("/projects", response_model=schemas.ProjectResponse, tags=["Projects"])
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    return service.create_project(db, project)

@router.get("/projects", response_model=schemas.ProjectListResponse, tags=["Projects"])
def get_projects(db: Session = Depends(get_db)):
    projects = service.get_all_projects(db)
    return {"message": "Lấy danh sách dự án thành công", "data": projects}

# --- Many-to-Many Assignment Route ---
@router.post("/employees/{employee_id}/projects/{project_id}", response_model=schemas.EmployeeResponse, tags=["Assignments"])
def assign_project(employee_id: int, project_id: int, db: Session = Depends(get_db)):
    employee = service.assign_project_to_employee(db, employee_id, project_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Nhân viên hoặc dự án không tồn tại!")
    return employee
