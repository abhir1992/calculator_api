# Modules
from fastapi import FastAPI
import uvicorn

# Assignments
app = FastAPI()

# App Functions
@app.get("/add")
def add(x, y):
    if not x or not y:
        return None
    value = int(x) + int(y)
    print("Value:", value)
    return value

@app.get("/subtract")
def subract(x, y):
    if not x or not y:
        return None
    x = int(x)
    y = int(y)
    value = None
    if x > y:
        value =  x - y
    else:
        value = y - x
    print("Value:", value)
    return value

@app.get("/multiply")
def multiply(x, y):
    if not x or not y:
        return None
    value = int(x) * int(y)
    return value

@app.get("/divide")
def division(x, y):
    if not x or not y:
        return None
    x = int(x)
    y = int(y)
    value = None
    if x > y:
        value = x / y
    else:
        value = y / x
    return value

def get_system_data():
    print("Hello User. How are you today?")

# Main
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9321)
    get_system_data()
