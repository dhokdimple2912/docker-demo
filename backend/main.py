from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {"message": "API is running"}

@app.get("/process")
def process_text(text:str):

    result = text.upper()
    return {"input":text,"output": result}