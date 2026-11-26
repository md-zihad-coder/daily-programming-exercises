from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def h():
    return { "hi": "my name is Zihad"}

@app.get("/aman")
def Aman():
    return {"message": "Aman Thanks for Guiding me brother "}
