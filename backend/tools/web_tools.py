import aiohttp

async def get_weather(city: str):
    url = f"https://wttr.in/{city}?format=j1"
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as r:
                data = await r.json()
                current = data["current_condition"][0]
                return {
                    "city": city,
                    "temp_c": current["temp_C"],
                    "temp_f": current["temp_F"],
                    "feels_like_c": current["FeelsLikeC"],
                    "humidity": current["humidity"],
                    "description": current["weatherDesc"][0]["value"],
                    "wind_kmph": current["windspeedKmph"],
                }
    except Exception as e:
        return {"error": str(e)}

async def search_web(query: str):
    url = f"https://ddg-api.herokuapp.com/search?query={query}&limit=3"
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=6)) as r:
                results = await r.json()
                return [{"title": r.get("title"), "snippet": r.get("snippet")} for r in results]
    except Exception as e:
        return {"error": str(e), "query": query}
