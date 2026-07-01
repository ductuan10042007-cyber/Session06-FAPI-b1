from fastapi import FastAPI

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.get("/courses")

def hien_thi():
    return courses

@app.get("/courses/{course_id}")

def chi_tiet(course_id:int):
    for course in courses:
        if course['id'] == course_id:
            return course
    