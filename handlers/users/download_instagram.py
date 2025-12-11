import httpx
from data import config

async def download_instagram(url):
    api_url = "https://auto-download-all-in-one.p.rapidapi.com/v1/social/autolink"
    payload = {"url": url}

    headers = {
        "content-type": "application/json",
        "X-RapidAPI-Key": config.RAPIDAPI_KEY,
        "X-RapidAPI-Host": "auto-download-all-in-one.p.rapidapi.com"
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(api_url, json=payload, headers=headers)

        try:
            return response.json()
        except Exception:
            return {"status": "error", "message": "API dan noto‘g‘ri javob qaytdi"}
