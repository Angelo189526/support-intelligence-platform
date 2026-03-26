from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Support Intelligence Platform API 🚀"}