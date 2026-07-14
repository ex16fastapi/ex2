from pydantic import BaseModel, ConfigDict
from typing import List, Optional

# --- Device Schemas ---
class DeviceBase(BaseModel):
    serial_number: str

class DeviceCreate(DeviceBase):
    employee_id: int

class DeviceResponse(DeviceBase):
    id: int
    employee_id: Optional[int] = None
    
    model_config = ConfigDict(from_attributes=True)

# --- Project Schemas ---
class ProjectBase(BaseModel):
    title: str

class ProjectCreate(ProjectBase):
    pass

class ProjectResponse(ProjectBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)

# --- Employee Schemas ---
class EmployeeBase(BaseModel):
    name: str

class EmployeeCreate(EmployeeBase):
    department_id: Optional[int] = None

class EmployeeResponse(EmployeeBase):
    id: int
    department_id: Optional[int] = None
    device: Optional[DeviceResponse] = None
    projects: List[ProjectResponse] = []

    model_config = ConfigDict(from_attributes=True)

# --- Department Schemas ---
class DepartmentBase(BaseModel):
    name: str

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentResponse(DepartmentBase):
    id: int
    employees: List[EmployeeResponse] = []

    model_config = ConfigDict(from_attributes=True)

# --- List Responses ---
class EmployeeListResponse(BaseModel):
    message: str
    data: List[EmployeeResponse]

class DepartmentListResponse(BaseModel):
    message: str
    data: List[DepartmentResponse]

class ProjectListResponse(BaseModel):
    message: str
    data: List[ProjectResponse]
