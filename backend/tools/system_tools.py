import asyncio
import psutil
from datetime import datetime

def get_time():
    return datetime.now().strftime("%A, %B %d, %Y at %I:%M:%S %p")

def get_system_stats():
    cpu = psutil.cpu_percent(interval=0.5)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    return {
        "cpu_percent": cpu,
        "ram_used_gb": round(ram.used / 1e9, 2),
        "ram_total_gb": round(ram.total / 1e9, 2),
        "ram_percent": ram.percent,
        "disk_used_gb": round(disk.used / 1e9, 2),
        "disk_total_gb": round(disk.total / 1e9, 2),
        "disk_percent": disk.percent,
    }

def get_battery():
    bat = psutil.sensors_battery()
    if bat is None:
        return {"error": "No battery detected"}
    return {
        "percent": round(bat.percent, 1),
        "charging": bat.power_plugged,
        "time_left_min": round(bat.secsleft / 60) if bat.secsleft > 0 else None,
    }

async def run_command(command: str):
    try:
        proc = await asyncio.create_subprocess_shell(
            command,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=10)
        out = stdout.decode(errors="ignore").strip()
        err = stderr.decode(errors="ignore").strip()
        return out or err or "Command completed with no output"
    except asyncio.TimeoutError:
        return "Command timed out after 10 seconds"
    except Exception as e:
        return f"Error: {e}"
