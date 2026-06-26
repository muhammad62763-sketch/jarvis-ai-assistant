from fastapi import APIRouter
from services.tool_executor import execute_tool
from pydantic import BaseModel

router = APIRouter()

class ToolRequest(BaseModel):
    name: str
    args: dict = {}

@router.post("/tools/run")
async def run_tool(req: ToolRequest):
    result = await execute_tool(req.name, req.args)
    return {"tool": req.name, "result": result}

@router.get("/tools")
async def list_tools():
    from tools.definitions import TOOL_DEFINITIONS
    return {"tools": [t["function"]["name"] for t in TOOL_DEFINITIONS]}
