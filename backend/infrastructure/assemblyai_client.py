import asyncio
import assemblyai as aai
from config.config import ASSEMBLYAI_API_KEY

aai.settings.api_key = ASSEMBLYAI_API_KEY

class RealtimeTranscriber:
    def __init__(self, on_partial=None, on_final=None):
        self.on_partial = on_partial
        self.on_final = on_final
        self._transcriber = None

    def _build(self):
        def on_open(session):
            print(f"[STT] Session: {session.session_id}")

        def on_data(transcript):
            if not transcript.text:
                return
            if isinstance(transcript, aai.RealtimeFinalTranscript):
                if self.on_final:
                    asyncio.get_event_loop().call_soon_threadsafe(
                        lambda: asyncio.ensure_future(self.on_final(transcript.text))
                    )
            else:
                if self.on_partial:
                    asyncio.get_event_loop().call_soon_threadsafe(
                        lambda: asyncio.ensure_future(self.on_partial(transcript.text))
                    )

        def on_error(error):
            print(f"[STT] Error: {error}")

        def on_close():
            print("[STT] Closed")

        self._transcriber = aai.RealtimeTranscriber(
            sample_rate=16_000,
            on_data=on_data,
            on_error=on_error,
            on_open=on_open,
            on_close=on_close,
            encoding=aai.AudioEncoding.pcm_s16le,
        )
        return self._transcriber

    def connect(self):
        t = self._build()
        t.connect()
        return t

    def stream(self, audio_chunk: bytes):
        if self._transcriber:
            self._transcriber.stream(audio_chunk)

    def close(self):
        if self._transcriber:
            self._transcriber.close()
