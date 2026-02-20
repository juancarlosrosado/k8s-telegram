from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, UploadFile, Form
import uvicorn
import json
import os

load_dotenv()

app = FastAPI(title="K8S Test API")


@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/return")
async def post_telegram():
    try:
        data = "funcionando"
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)