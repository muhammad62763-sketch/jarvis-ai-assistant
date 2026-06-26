import aiofiles
import os

async def read_file(path: str):
    try:
        if not os.path.exists(path):
            return {"error": f"File not found: {path}"}
        if os.path.getsize(path) > 100_000:
            return {"error": "File too large (>100KB)"}
        async with aiofiles.open(path, "r", errors="ignore") as f:
            content = await f.read()
        return {"path": path, "content": content[:3000]}
    except Exception as e:
        return {"error": str(e)}

async def write_file(path: str, content: str):
    try:
        async with aiofiles.open(path, "w") as f:
            await f.write(content)
        return {"success": True, "path": path, "bytes_written": len(content)}
    except Exception as e:
        return {"error": str(e)}
