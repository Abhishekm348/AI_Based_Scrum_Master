from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from ai_service import ai_service
from typing import List

app = FastAPI(title="AI Scrum Master", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StandupUpdate(BaseModel):
    name: str
    yesterday: str
    today: str
    blockers: str

class StandupRequest(BaseModel):
    updates: List[StandupUpdate]

@app.get("/")
async def read_root():
    return {"message": "AI Scrum Master is running!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "AI Scrum Master Backend"}

@app.post("/generate-standup-summary")
async def generate_standup_summary(request: StandupRequest):
    try:
        updates_text = ""
        for update in request.updates:
            updates_text += f"""
            {update.name}:
            - Yesterday: {update.yesterday}
            - Today: {update.today}
            - Blockers: {update.blockers}
            
            """
        
        summary = await ai_service.generate_standup_summary(updates_text)
        return {"summary": summary, "status": "success"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
