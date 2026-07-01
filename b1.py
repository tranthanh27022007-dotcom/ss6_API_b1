from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CreateCourse(BaseModel):
    id: int = Field(..., gt=0)
    code: str
    name: str
    duration: int = Field(..., gt=0)
    fee: float = Field(..., gt=0)

@app.post("/courses", tags=["Course"])
async def add_courses(new_course: CreateCourse):
    for course in courses:
        if course["id"] == new_course.id:
            raise HTTPException(
                status_code=400,
                detail="ID đã tồn tại."
            )

    courses.append(new_course.dict())

    return {
        "message": "Thêm thành công!",
        "data": new_course
    }

@app.get("/courses", tags=["Course"])
async def show_list_course():
    return {
        "message": "Chạy thành công",
        "data": courses
    }

@app.get("/courses/{courses_id}", tags=["Course"])
async def show_course_id(courses_id: int):
    for course in courses:
        if course["id"] == courses_id:
            return {
                "message": "Lấy thành công",
                "data": course
            }

    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy khóa học có ID = {courses_id}"
    )

@app.put("/courses/{courses_id}", tags=["Course"])
async def update_courses(courses_id: int, update_course: CreateCourse):
    for course in courses:
        if course["id"] == courses_id:
            data = update_course.dict()
            data["id"] = courses_id
            course.update(data)

            return {
                "message": "Cập nhật thành công",
                "data": course
            }

    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy khóa học có ID: {courses_id}"
    )

@app.delete("/courses/{courses_id}", tags=["Course"])
async def delete_courses(courses_id: int):
    for i in courses:
        if i['id'] == courses_id:
            courses.remove(i)
            return{
                'message': 'Xóa thành công',
                'data': i
            }
    raise HTTPException(
        status_code=404,
        detail=f'Không tìm thấy công việc có id {courses_id}'
    )