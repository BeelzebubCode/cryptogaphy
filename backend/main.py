"""
Vigenère Cipher - Backend API
FastAPI server
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from cipher import VigenereCipher
import os

app = FastAPI(
    title="Vigenère Cipher API",
    description="API สำหรับเข้ารหัส/ถอดรหัสแบบ Vigenère Cipher",
    version="1.0.0"
)

# CORS - อนุญาตให้ frontend เรียกได้
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== Models ====================
class CipherRequest(BaseModel):
    text: str
    key: str
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "text": "HELLO WORLD",
                    "key": "SECRET"
                }
            ]
        }
    }


class CipherResponse(BaseModel):
    result: str
    original: str
    key: str
    operation: str


class ErrorResponse(BaseModel):
    error: str


# ==================== API Routes ====================
@app.get("/api")
async def root():
    """API Health Check"""
    return {"status": "ok", "message": "Vigenère Cipher API"}


@app.post("/api/encrypt", response_model=CipherResponse)
async def encrypt(request: CipherRequest):
    """
    เข้ารหัสข้อความ
    
    - **text**: ข้อความที่ต้องการเข้ารหัส
    - **key**: รหัสลับ (A-Z)
    """
    if not request.text:
        raise HTTPException(status_code=400, detail="Text is required")
    if not request.key:
        raise HTTPException(status_code=400, detail="Key is required")
    
    # ตรวจสอบ key
    clean_key = ''.join(c for c in request.key if c.isalpha())
    if not clean_key:
        raise HTTPException(status_code=400, detail="Key must contain letters A-Z")
    
    cipher = VigenereCipher(clean_key)
    result = cipher.encrypt(request.text)
    
    return CipherResponse(
        result=result,
        original=request.text,
        key=clean_key.upper(),
        operation="encrypt"
    )


@app.post("/api/decrypt", response_model=CipherResponse)
async def decrypt(request: CipherRequest):
    """
    ถอดรหัสข้อความ
    
    - **text**: ข้อความที่ต้องการถอดรหัส
    - **key**: รหัสลับ (A-Z)
    """
    if not request.text:
        raise HTTPException(status_code=400, detail="Text is required")
    if not request.key:
        raise HTTPException(status_code=400, detail="Key is required")
    
    clean_key = ''.join(c for c in request.key if c.isalpha())
    if not clean_key:
        raise HTTPException(status_code=400, detail="Key must contain letters A-Z")
    
    cipher = VigenereCipher(clean_key)
    result = cipher.decrypt(request.text)
    
    return CipherResponse(
        result=result,
        original=request.text,
        key=clean_key.upper(),
        operation="decrypt"
    )


# ==================== Serve Frontend ====================
# Mount static files (frontend)
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
if os.path.exists(frontend_path):
    
    @app.get("/")
    async def serve_frontend():
        """Serve frontend"""
        return FileResponse(os.path.join(frontend_path, "index.html"))
    
    @app.get("/style.css")
    async def serve_css():
        """Serve CSS"""
        return FileResponse(os.path.join(frontend_path, "style.css"))
    
    @app.get("/script.js")
    async def serve_js():
        """Serve JavaScript"""
        return FileResponse(os.path.join(frontend_path, "script.js"))


# ==================== Run ====================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)