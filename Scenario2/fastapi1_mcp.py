from fastapi import FastAPI
from fastapi_mcp import FastApiMCP
app = FastAPI(title="My FastAPI Application", version="1.0.0")
@app.post("/multiply")
async def multiply_numbers(a: int, b: int) -> dict:
    result = a * b
    return {"result": result}
@app.post("/add")
async def add_numbers(a: int, b: int) -> dict:
    result = a + b
    return {"result": result}
@app.post("/subtract")
async def subtract_numbers(a: int, b: int) -> dict:
    result = a - b
    return {"result": result}
@app.post("/divide")
async def divide_numbers(a: int, b: int) -> dict:
    if b == 0:
        return {"error": "Division by zero is not allowed."}
    result = a / b
    return {"result": result}
mcp = FastApiMCP(app, name="CalculatorMCP")
mcp.mount_http()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)