from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from tasks.web_search import search_web
from tasks.app_launcher import open_app

app = FastAPI()

# Allow all CORS origins for easy testing/deployment
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CommandRequest(BaseModel):
    command: str

@app.post("/search")
async def search(request: CommandRequest):
    search_web(request.command)
    return {"status": "search started"}

@app.post("/command")
async def command(request: CommandRequest):
    cmd = request.command.lower()
    if any(cmd.startswith(kw) for kw in ["open", "launch", "play"]):
        open_app(cmd)
        return {"status": "app launch attempted"}
    else:
        search_web(cmd)
        return {"status": "search started"}

@app.get("/")
async def root():
    return {"message": "Voice Assistant API is running"} 