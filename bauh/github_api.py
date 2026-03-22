import os
import base64
import requests
from pathlib import Path

class GitHubAPI:
    def __init__(self, token: str = None, owner: str = None, repo: str = None):
        self.token = token or os.environ.get('GITHUB_TOKEN')
        self.owner = owner
        self.repo = repo
        self.headers = {
            'Authorization': f'Bearer {self.token}',
            'Accept': 'application/vnd.github+json'
        }

    def upload_file(self, path: str, content: str, message: str = "Upload", owner: str = None, repo: str = None) -> dict:
        owner = owner or self.owner
        repo = repo or self.repo
        url = f'https://api.github.com/repos/{owner}/{repo}/contents/{path}'
        
        existing = self._get_sha(path, owner, repo)
        data = {
            'message': message,
            'content': base64.b64encode(content.encode()).decode()
        }
        if existing:
            data['sha'] = existing

        resp = requests.put(url, headers=self.headers, json=data)
        resp.raise_for_status()
        return resp.json()

    def download_file(self, path: str, owner: str = None, repo: str = None) -> str:
        owner = owner or self.owner
        repo = repo or self.repo
        url = f'https://api.github.com/repos/{owner}/{repo}/contents/{path}'
        resp = requests.get(url, headers=self.headers)
        resp.raise_for_status()
        data = resp.json()
        return base64.b64decode(data['content']).decode()

    def _get_sha(self, path: str, owner: str, repo: str) -> str:
        url = f'https://api.github.com/repos/{owner}/{repo}/contents/{path}'
        resp = requests.get(url, headers=self.headers)
        if resp.status_code == 200:
            return resp.json().get('sha')
        return None

    def list_files(self, path: str = "", owner: str = None, repo: str = None) -> list:
        owner = owner or self.owner
        repo = repo or self.repo
        url = f'https://api.github.com/repos/{owner}/{repo}/contents/{path}'
        resp = requests.get(url, headers=self.headers)
        resp.raise_for_status()
        return resp.json()

    def delete_file(self, path: str, message: str = "Delete", owner: str = None, repo: str = None) -> dict:
        owner = owner or self.owner
        repo = repo or self.repo
        url = f'https://api.github.com/repos/{owner}/{repo}/contents/{path}'
        sha = self._get_sha(path, owner, repo)
        if not sha:
            raise ValueError(f"File {path} not found")
        
        resp = requests.delete(url, headers=self.headers, json={'message': message, 'sha': sha})
        resp.raise_for_status()
        return resp.json()


def from_config(config_path: str = None) -> GitHubAPI:
    if config_path is None:
        config_path = Path.home() / '.config' / 'compatflow' / 'github.conf'
    
    config_path = Path(config_path)
    if not config_path.exists():
        raise FileNotFoundError(f"Config not found: {config_path}")

    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        raise ValueError("GITHUB_TOKEN not set in environment")

    with open(config_path) as f:
        lines = f.read().strip().split('\n')
    
    owner = repo = None
    for line in lines:
        if line.startswith('owner='):
            owner = line.split('=', 1)[1]
        elif line.startswith('repo='):
            repo = line.split('=', 1)[1]
    
    return GitHubAPI(token=token, owner=owner, repo=repo)
