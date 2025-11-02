from fastapi import FastAPI
import uvicorn
import os

app = FastAPI(title="Simple OCR API")

@app.get("/")
async def root():
    return {"message": "Simple OCR API - Running!", "status": "success"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
