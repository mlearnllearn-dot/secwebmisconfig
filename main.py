from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
import traceback
from pydantic import BaseModel
from scanner import scan_website
from ai import analyze_results

load_dotenv()

app = FastAPI()

# CORS setup
frontend_url = os.getenv("FRONTEND_URL", "http://localhost:4200")
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=[frontend_url],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic model for request body
class ScanRequest(BaseModel):
    url: str

@app.get("/")
def root():
    return {"message": "Web Security Misconfiguration Detector API"}

@app.post("/scan/")
async def scan(request: ScanRequest):
    """
    Scan a website for security misconfigurations and return AI analysis.
    """
    url = request.url.strip()
    if not url.startswith("http"):
        raise HTTPException(status_code=400, detail="Invalid URL. Must start with http or https.")

    try:
        results = scan_website(url)
        ai_analysis = analyze_results(results)
        return {"scan_results": results, "analysis": ai_analysis}
    except Exception as e:
        traceback.print_exc()  # Print full traceback to console
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")
