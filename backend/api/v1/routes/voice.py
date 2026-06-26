import asyncio
import json
import uuid
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from services.orchestrator import JarvisOrchestrator
from infrastructure.assemblyai_client import RealtimeTranscriber

router = APIRouter()

@router.websocket("/ws/voice")
async def voice_ws(websocket: WebSocket):
    await websocket.accept()
    session_id = str(uuid.uuid4())
    orchestrator = JarvisOrchestrator(
        session_id=session_id,
        ws_send=lambda data: websocket.send_json(data)
    )
    await orchestrator.load_history()

    transcriber = RealtimeTranscriber(
        on_partial=lambda t: asyncio.ensure_future(
            websocket.send_json({"type": "partial", "text": t})
        ),
        on_final=lambda t: asyncio.ensure_future(
            orchestrator.process_text(t)
        )
    )

    transcriber.connect()
    await websocket.send_json({"type": "ready", "session_id": session_id})

    try:
        while True:
            data = await websocket.receive()
            if "bytes" in data:
                transcriber.stream(data["bytes"])
            elif "text" in data:
                msg = json.loads(data["text"])
                if msg.get("type") == "text_input":
                    await orchestrator.process_text(msg["text"])
    except WebSocketDisconnect:
        transcriber.close()
    except Exception as e:
        print(f"[WS] Error: {e}")
        transcriber.close()
