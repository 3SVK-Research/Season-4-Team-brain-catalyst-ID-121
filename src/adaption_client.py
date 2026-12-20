"""Optional, account-configured Adaption REST client.

No official SDK endpoint or method is assumed. Set ADAPTATION_BASE_URL to an
account-provided API base and ADAPTATION_API_KEY to its credential. Requests
are disabled unless both are configured.
"""
import os
from typing import Optional
import requests


class AdaptionClient:
    def __init__(self) -> None:
        self.base_url = os.getenv("ADAPTATION_BASE_URL", "").rstrip("/")
        self.api_key = os.getenv("ADAPTATION_API_KEY", "")

    def enabled(self) -> bool:
        return bool(self.base_url and self.api_key)

    def request(self, method: str, path: str, **kwargs) -> Optional[dict]:
        if not self.enabled():
            return None
        response = requests.request(
            method.upper(),
            f"{self.base_url}/{path.lstrip('/')}",
            headers={"Authorization": f"Bearer {self.api_key}", "Accept": "application/json"},
            timeout=30,
            **kwargs,
        )
        response.raise_for_status()
        if not response.content:
            return {}
        return response.json()

