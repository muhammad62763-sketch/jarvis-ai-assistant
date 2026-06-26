from openai import AsyncOpenAI
from config.config import GROK_API_KEY, GROK_BASE_URL, GROK_MODEL

client = AsyncOpenAI(api_key=GROK_API_KEY, base_url=GROK_BASE_URL)

SYSTEM_PROMPT = """You are JARVIS, an ultra-fast AI voice assistant.
You are helpful, concise, and witty. Keep responses short (1-3 sentences) unless asked for detail.
You have access to tools and can run commands, check system stats, and search the web.
Always respond in natural spoken English — no markdown, no bullet points."""

async def stream_response(messages: list, tools: list = None, on_token=None):
    kwargs = {
        "model": GROK_MODEL,
        "messages": messages,
        "stream": True,
        "temperature": 0.7,
        "max_tokens": 512,
    }
    if tools:
        kwargs["tools"] = tools
        kwargs["tool_choice"] = "auto"

    full_text = ""
    tool_calls_data = []

    async with await client.chat.completions.create(**kwargs) as stream:
        async for chunk in stream:
            delta = chunk.choices[0].delta if chunk.choices else None
            if delta is None:
                continue
            if delta.content:
                full_text += delta.content
                if on_token:
                    await on_token(delta.content)
            if hasattr(delta, "tool_calls") and delta.tool_calls:
                for tc in delta.tool_calls:
                    tool_calls_data.append(tc)

    return full_text, tool_calls_data

def build_messages(history: list, user_input: str) -> list:
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    msgs.extend(history[-20:])
    msgs.append({"role": "user", "content": user_input})
    return msgs
