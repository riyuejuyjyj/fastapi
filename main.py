from fastapi import FastAPI

# 创造app借口
app = FastAPI()


@app.get("/")
async def root():
    return {"message": "hello world"}
