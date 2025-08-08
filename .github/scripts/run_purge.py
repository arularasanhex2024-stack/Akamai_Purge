import os
import yaml
import httpx
from dotenv import load_dotenv

load_dotenv()

def purge_from_yaml():
    with open("purge.yaml", "r") as f:
        config = yaml.safe_load(f)

    purge_type = config.get("type")
    env = config.get("env", "production")
    objects = config.get("objects", [])

    if purge_type not in ["url", "tag", "cpcode"]:
        raise Exception("Invalid purge type")

    payload = {"objects": objects}
    base_url = os.environ["AKAMAI_HOST"]
    endpoint = f"{base_url}/ccu/v3/invalidate/{purge_type}/{env}"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"EG1-HMAC-SHA256 client_token={os.environ['AKAMAI_CLIENT_TOKEN']};access_token={os.environ['AKAMAI_ACCESS_TOKEN']};"
    }

    response = httpx.post(endpoint, headers=headers, json=payload)

    if response.status_code != 201:
        raise Exception(f"Error purging: {response.status_code} {response.text}")

    print("✅ Purge triggered successfully")
    print(response.json())

if __name__ == "__main__":
    purge_from_yaml()
