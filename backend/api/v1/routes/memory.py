from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from database.connection import get_db
from database.models import Memory, ConversationHistory
from pydantic import BaseModel

router = APIRouter()

class MemoryItem(BaseModel):
    key: str
    value: str

@router.get("/memory")
async def list_memory(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Memory))
    items = result.scalars().all()
    return [{"key": m.key, "value": m.value} for m in items]

@router.post("/memory")
async def set_memory(item: MemoryItem, db: AsyncSession = Depends(get_db)):
    existing = await db.execute(select(Memory).where(Memory.key == item.key))
    mem = existing.scalar_one_or_none()
    if mem:
        mem.value = item.value
    else:
        db.add(Memory(key=item.key, value=item.value))
    await db.commit()
    return {"success": True}

@router.delete("/memory/{key}")
async def delete_memory(key: str, db: AsyncSession = Depends(get_db)):
    await db.execute(delete(Memory).where(Memory.key == key))
    await db.commit()
    return {"success": True}

@router.get("/history/{session_id}")
async def get_history(session_id: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(ConversationHistory)
        .where(ConversationHistory.session_id == session_id)
        .order_by(ConversationHistory.created_at)
    )
    rows = result.scalars().all()
    return [{"role": r.role, "content": r.content, "time": str(r.created_at)} for r in rows]
