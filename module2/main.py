from fastapi import FastAPI 

app = FastAPI() 

@app.get("/")
def hello():
    return "Student Management System API" 

@app.get("/about")
def hello():
    return "A fully functional API to manage Student record"