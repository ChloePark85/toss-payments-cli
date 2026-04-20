import base64
import os
from typing import Optional, Dict, Any

import requests

DEFAULT_BASE = os.environ.get("TOSS_BASE_URL", "https://api.tosspayments.com/v1")

class TossClient:
    def __init__(self, secret_key: Optional[str] = None, base_url: Optional[str] = None, timeout: int = 20):
        self.secret_key = secret_key or os.environ.get("TOSS_SECRET_KEY")
        if not self.secret_key:
            raise ValueError("TOSS_SECRET_KEY is required (export TOSS_SECRET_KEY=...) or pass secret_key explicitly")
        self.base_url = (base_url or os.environ.get("TOSS_BASE_URL") or DEFAULT_BASE).rstrip("/")
        self.timeout = timeout

        # Toss uses Basic auth with the secret key as username and an empty password.
        token = base64.b64encode(f"{self.secret_key}:".encode()).decode()
        self._auth_header = {"Authorization": f"Basic {token}"}

    def _url(self, path: str) -> str:
        if not path.startswith('/'):
            path = '/' + path
        return f"{self.base_url}{path}"

    def _request(self, method: str, path: str, **kwargs) -> Dict[str, Any]:
        headers = kwargs.pop("headers", {})
        headers.update(self._auth_header)
        headers.setdefault("Content-Type", "application/json")
        url = self._url(path)
        resp = requests.request(method, url, headers=headers, timeout=self.timeout, **kwargs)
        if resp.status_code >= 400:
            # include body for debugging
            try:
                data = resp.json()
            except Exception:
                data = {"raw": resp.text}
            raise requests.HTTPError(f"HTTP {resp.status_code} for {method} {url}: {data}")
        try:
            return resp.json()
        except Exception:
            return {"raw": resp.text}

    # GET /payments/{paymentKey}
    def get_payment(self, payment_key: str) -> Dict[str, Any]:
        return self._request("GET", f"/payments/{payment_key}")

    # POST /payments/{paymentKey}/cancel
    def cancel_payment(self, payment_key: str, reason: str, amount: Optional[int] = None) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"cancelReason": reason}
        if amount is not None:
            payload["cancelAmount"] = amount
        return self._request("POST", f"/payments/{payment_key}/cancel", json=payload)
