"""Harbor partner API client."""

import requests

BASE_URL = "https://api.harborfinancial.example/v1"


class Client:
    def __init__(self, api_key: str, base_url: str = BASE_URL, timeout: float = 10.0):
        self._session = requests.Session()
        self._session.headers["Authorization"] = f"Bearer {api_key}"
        self._base = base_url
        self._timeout = timeout
        self.loans = _Loans(self)
        self.payments = _Payments(self)

    def _get(self, path: str) -> dict:
        r = self._session.get(self._base + path, timeout=self._timeout)
        r.raise_for_status()
        return r.json()

    def _post(self, path: str, body: dict) -> dict:
        r = self._session.post(self._base + path, json=body, timeout=self._timeout)
        r.raise_for_status()
        return r.json()


class _Loans:
    def __init__(self, client: Client):
        self._c = client

    def get(self, loan_id: str) -> dict:
        return self._c._get(f"/loans/{loan_id}")


class _Payments:
    def __init__(self, client: Client):
        self._c = client

    def create(self, loan_id: str, amount: str, method: str = "ach") -> dict:
        return self._c._post("/payments", {"loan_id": loan_id, "amount": amount, "method": method})
