from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Career Copilot is running"}