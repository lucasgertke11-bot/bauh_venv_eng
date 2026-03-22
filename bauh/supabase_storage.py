import os
import requests

SUPABASE_URL = os.environ.get('SUPABASE_URL', 'https://your-project.supabase.co')
SUPABASE_KEY = os.environ.get('SUPABASE_KEY', 'your-supabase-key')

def upload(path: str, content: str, bucket: str = "compatflow") -> bool:
    try:
        url = f"{SUPABASE_URL}/storage/v1/object/{bucket}/{path}"
        headers = {
            "apikey": SUPABASE_KEY,
            "Authorization": f"Bearer {SUPABASE_KEY}",
            "Content-Type": "application/octet-stream"
        }
        resp = requests.post(url, data=content.encode(), headers=headers)
        return resp.status_code in (200, 201)
    except:
        return False

def download(path: str, bucket: str = "compatflow") -> str:
    try:
        url = f"{SUPABASE_URL}/storage/v1/object/public/{bucket}/{path}"
        resp = requests.get(url)
        if resp.status_code == 200:
            return resp.text
        return None
    except:
        return None

def delete(path: str, bucket: str = "compatflow") -> bool:
    try:
        url = f"{SUPABASE_URL}/storage/v1/object/{bucket}/{path}"
        headers = {
            "apikey": SUPABASE_KEY,
            "Authorization": f"Bearer {SUPABASE_KEY}"
        }
        resp = requests.delete(url, headers=headers)
        return resp.status_code == 200
    except:
        return False
