from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

class PurgeRequest(BaseModel):
    objects: list[str]
    type: str  # url, tag, cpcode
    env: str   # staging, production

@router.post("/purge")
async def purge_content(request: PurgeRequest):
    base_url = os.getenv("AKAMAI_HOST")
    client_token = os.getenv("AKAMAI_CLIENT_TOKEN")
    client_secret = os.getenv("AKAMAI_CLIENT_SECRET")
    access_token = os.getenv("AKAMAI_ACCESS_TOKEN")

    if request.type not in ["url", "cpcode", "tag"]:
        raise HTTPException(status_code=400, detail="Invalid purge type")

    endpoint = f"{base_url}/ccu/v3/invalidate/{request.type}/{request.env}"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"EG1-HMAC-SHA256 client_token={client_token};access_token={access_token};"
    }

    payload = {"objects": request.objects}

    async with httpx.AsyncClient() as client:
        response = await client.post(endpoint, headers=headers, json=payload)

    if response.status_code != 201:
        raise HTTPException(status_code=response.status_code, detail=response.text)

    return {"status": "Purge request submitted", "response": response.json()}
