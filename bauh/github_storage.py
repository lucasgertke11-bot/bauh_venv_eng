import os
import base64
import requests
from pathlib import Path

class GitHubStorage:
    def __init__(self, owner: str = None, repo: str = None):
        self.owner = owner or os.environ.get('GITHUB_OWNER', 'your-owner')
        self.repo = repo or os.environ.get('GITHUB_REPO', 'your-repo')
        self.token = os.environ.get('GITHUB_TOKEN', 'your-github-token')
        self.headers = {
            'Authorization': f'Bearer {self.token}',
            'Accept': 'application/vnd.github+json',
            'X-GitHub-Api-Version': '2022-11-28'
        }
        self.base_url = f'https://api.github.com/repos/{self.owner}/{self.repo}'

    def upload(self, path: str, content: str, message: str = "Upload") -> bool:
        try:
            url = f'{self.base_url}/contents/{path}'
            sha = self._get_sha(path)
            data = {
                'message': message,
                'content': base64.b64encode(content.encode()).decode()
            }
            if sha:
                data['sha'] = sha
            resp = requests.put(url, headers=self.headers, json=data)
            return resp.status_code in (200, 201)
        except:
            return False

    def download(self, path: str) -> str:
        try:
            url = f'{self.base_url}/contents/{path}'
            resp = requests.get(url, headers=self.headers)
            if resp.status_code == 200:
                data = resp.json()
                return base64.b64decode(data['content']).decode()
            return None
        except:
            return None

    def _get_sha(self, path: str) -> str:
        try:
            url = f'{self.base_url}/contents/{path}'
            resp = requests.get(url, headers=self.headers)
            if resp.status_code == 200:
                return resp.json().get('sha')
        except:
            pass
        return None

    def list_files(self, path: str = "") -> list:
        try:
            url = f'{self.base_url}/contents/{path}'
            resp = requests.get(url, headers=self.headers)
            if resp.status_code == 200:
                return resp.json()
            return []
        except:
            return []
