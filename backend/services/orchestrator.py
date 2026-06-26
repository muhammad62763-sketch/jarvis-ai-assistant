import asyncio
import json
from infrastructure.assemblyai_client import RealtimeTranscriber
from infrastructure.grok_client import stream_response, build_messages
from services.tool_executor import execute_tool
from database.connection import AsyncSessionLocal
from database import models
from sqlalchemy import select
from tools.definitions import TOOL_DEFINITIONS

class JarvisOrchestrator:
    def __init__(self, session_id: str, ws_send):
        self.session_id = session_id
        self.ws_send = ws_send
        self.history = []
        self._loaded = False

    async def load_history(self):
        async with AsyncSessionLocal() as db:
            result = await db.execute(
                select(models.ConversationHistory)
                .where(models.ConversationHistory.session_id == self.session_id)
                .order_by(models.ConversationHistory.created_at)
                .limit(40)
            )
            rows = result.scalars().all()
            self.history = [{"role": r.role, "content": r.content} for r in rows]
        self._loaded = True

    async def save_turn(self, role: str, content: str):
        async with AsyncSessionLocal() as db:
            db.add(models.ConversationHistory(
                session_id=self.session_id, role=role, content=content
            ))
            await db.commit()

    async def process_text(self, user_text: str):
        if not self._loaded:
            await self.load_history()

        await self.ws_send({"type": "user_text", "text": user_text})
        await self.save_turn("user", user_text)

        messages = build_messages(self.history, user_text)
        response_text = ""

        async def on_token(token):
            nonlocal response_text
            response_text += token
            await self.ws_send({"type": "token", "text": token})

        full_text, tool_calls = await stream_response(
            messages, tools=TOOL_DEFINITIONS, on_token=on_token
        )

        if tool_calls:
            for tc in tool_calls:
                try:
                    name = tc.function.name
                    args = json.loads(tc.function.arguments or "{}")
                    await self.ws_send({"type": "tool_start", "tool": name})
                    result = await execute_tool(name, args)
                    await self.ws_send({"type": "tool_result", "tool": name, "result": result})
                    messages.append({"role": "assistant", "content": None, "tool_calls": [tc]})
                    messages.append({"role": "tool", "tool_call_id": tc.id, "content": str(result)})
                    follow_up, _ = await stream_response(messages, on_token=on_token)
                    full_text += follow_up
                except Exception as e:
                    await self.ws_send({"type": "tool_error", "error": str(e)})

        await self.ws_send({"type": "response_done", "text": full_text})
        self.history.append({"role": "user", "content": user_text})
        self.history.append({"role": "assistant", "content": full_text})
        await self.save_turn("assistant", full_text)
