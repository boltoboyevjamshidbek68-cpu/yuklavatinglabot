import httpx
from data import config   # .env dagi RAPIDAPI_KEY shu orqali olinadi

async def download_tiktok(url):
    api_url = "https://auto-download-all-in-one.p.rapidapi.com/v1/social/autolink"
    payload = {"url": url}

    headers = {
        "content-type": "application/json",
        "X-RapidAPI-Key": config.RAPIDAPI_KEY,   # .env -> RAPIDAPI_KEY
        "X-RapidAPI-Host": "auto-download-all-in-one.p.rapidapi.com"
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(api_url, json=payload, headers=headers)

        # xavfsizlik: API error bo'lsa try/catch holda qaytarish yaxshi
        try:
            return response.json()
        except Exception:
            return {"status": "error", "message": "API dan noto‘g‘ri javob qaytdi"}
