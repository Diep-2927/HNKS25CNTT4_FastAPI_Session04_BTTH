from fastapi import FastAPI

app = FastAPI()

courses = [
    {"id": 1, "name": "Python Basic", "category": "backend", "price": 3000000, "mode": "online"},
    {"id": 2, "name": "Java Web", "category": "backend", "price": 5000000, "mode": "offline"},
    {"id": 3, "name": "Web Frontend", "category": "frontend", "price": 4000000, "mode": "online"}
]

@app.get("/courses")
def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def get_search(mode: str = None, category: str = None):
    filtered_courses = courses

    if mode:
        filtered_courses = [c for c in filtered_courses if c["mode"] == mode]
    if category:
        filtered_courses = [c for c in filtered_courses if c["category"] == category]
        
    return {
        "message": "Tìm kiếm thành công",
        "data": filtered_courses
    }

@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    course = next((c for c in courses if c["id"] == course_id), None)
    
    if course:
        return {
            "message": "Tìm thấy khóa học",
            "data": course
        }
    else:
        return "Không tìm thấy khóa học"