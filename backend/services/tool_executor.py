import asyncio
from tools import system_tools, web_tools, file_tools

TOOL_MAP = {
    "get_time": system_tools.get_time,
    "get_system_stats": system_tools.get_system_stats,
    "get_battery": system_tools.get_battery,
    "run_command": system_tools.run_command,
    "get_weather": web_tools.get_weather,
    "search_web": web_tools.search_web,
    "read_file": file_tools.read_file,
    "write_file": file_tools.write_file,
}

async def execute_tool(name: str, args: dict):
    fn = TOOL_MAP.get(name)
    if fn is None:
        return f"Unknown tool: {name}"
    if asyncio.iscoroutinefunction(fn):
        return await fn(**args)
    return fn(**args)
