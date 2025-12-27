from fastapi import FastAPI
app=FastAPI(title="calci")

@app.get("/")
def home():
    return {"welcome to my calculator app"}
@app.get("/add")
def add(a:int,b:int):
    return {"result":a+b}

@app.get("/sub")
def add(a:int,b:int):
    return {"result":a-b}

@app.get("/mul")
def add(a:int,b:int):
    return {"result":a*b}

@app.get("/div")
def add(a:int,b:int):
    if b==0:
        return {"error":"division by zero not allowed"}
    
    return {"result":a/b}