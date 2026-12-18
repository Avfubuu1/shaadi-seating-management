from fastapi import FastAPI
app= FastAPI(title= "Shaadi Seating Management API")
@app.get("/")
def home():
    return{
        "message": "Shaadi Seating Management API is running"
    }