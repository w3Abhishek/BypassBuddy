from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import json
import os
from fastapi.staticfiles import StaticFiles
from app.core.loader import get_module_name, load_bypass_function

app = FastAPI(
    title="BypassBuddy API",
    description="A modular API to bypass various link shorteners.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class BypassResponse(BaseModel):
    input: str
    resolved: Optional[str] = None
    error: Optional[str] = None

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/supported_sites")
async def get_supported_sites():
    """
    Returns a list of supported domains.
    """
    try:
        with open("app/mapping.json", "r") as f:
            mapping = json.load(f)
        return {"count": len(mapping), "sites": list(mapping.keys())}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load supported sites: {str(e)}")

@app.get("/bypass", response_model=BypassResponse)
def bypass_url(url: str = Query(..., description="The URL to bypass")):
    module_name = get_module_name(url)
    if not module_name:
        raise HTTPException(status_code=400, detail="Unsupported domain")

    bypass_func = load_bypass_function(module_name)
    if not bypass_func:
        raise HTTPException(status_code=500, detail=f"Module '{module_name}' not found or invalid")

    try:
        resolved_url = bypass_func(url)
        if not resolved_url:
             raise HTTPException(status_code=502, detail="Failed to resolve URL")
        return BypassResponse(input=url, resolved=resolved_url)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Bypass failed: {str(e)}")

# Mount static files for local development
if os.path.exists("public"):
    app.mount("/", StaticFiles(directory="public", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
