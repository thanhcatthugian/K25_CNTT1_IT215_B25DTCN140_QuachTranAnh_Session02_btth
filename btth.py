from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Course(BaseModel):
    id:int
    code:str
    name:str
    level:str
    price:int

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 0,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]

@app.get("/health")

def get_health():
    return{
        "messege": "API is running"
    }

@app.get("/courses")

def show_list():
    course_list = []
    for i in courses:
        course_list.append(i)
    return{
        "messege": "Course list",
        "data": course_list
    }

@app.get("/course-id")

def show_id():
    course_list = []
    for i in courses:
        if i["id"]<=0:
            return {
                "messege": "Id không hợp lệ",
                "data": i
            }
        else:
            course_list.append(i)
    if not course_list:
        return {
            "messege":"Không tìm thấy khóa học",
            "error": 404
        }
    else:
        return {
            "messege": "Thông tin khóa học",
            "data": course_list
        }

        