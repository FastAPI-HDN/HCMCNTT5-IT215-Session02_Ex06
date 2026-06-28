from fastapi import FastAPI, HTTPException, status

app = FastAPI(
    title="Hệ thống Quản lý Khóa học nâng cao",
    description="API cung cấp thông tin khóa học và kiểm tra trạng thái hệ thống.",
    version="1.0.0"
)

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "WD201",
        "name": "Web Development with FastAPI",
        "level": "intermediate",
        "price": 2500000
    }
]

@app.get("/health", tags=["Hệ thống"])
def check_health():
    return {"message": "API is running"}

@app.get("/courses", tags=["Khóa học"])
def get_all_courses():
    return courses

@app.get("/courses/{course_id}", tags=["Khóa học"])
def get_course_detail(course_id: int):
    if course_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID khóa học không hợp lệ. ID phải lớn hơn 0."
        )
    
    for course in courses:
        if course["id"] == course_id:
            return course
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Không tìm thấy khóa học với ID bằng {course_id}"
    )