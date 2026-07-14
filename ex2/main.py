from fastapi import FastAPI, Depends, HTTPException
from database import Base, get_db, engine
from sqlalchemy.orm import Session
from sqlalchemy import text
# Import các model để Base.metadata nhận diện và tự động tạo bảng
from app.models.models import Department, Employee, Device, Project, employee_project
from app.routers.routers import router as main_router

app = FastAPI(
    title="QUẢN LÝ DỰ ÁN API (Session 16 - Ex2)"
)

# Tạo các bảng trong cơ sở dữ liệu nếu chưa tồn tại
Base.metadata.create_all(bind=engine)

app.include_router(main_router)

@app.get("/test-connection", tags=["Utility"])
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "Kết nối MySQL thành công!"
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Kết nối thất bại: {str(e)}")
