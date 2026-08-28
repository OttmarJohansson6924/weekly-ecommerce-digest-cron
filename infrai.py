"""Small Infrai REST client used by the weekly digest scheduler."""
import json
import os
import time
import uuid
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE_URL = "https://api.infrai.cc"


def _post(path: str, body: dict, idempotency_key: str) -> dict:
    """POST an Infrai request, retrying rate limits without duplicating writes."""
    api_key = os.environ["INFRAI_API_KEY"]
    payload = json.dumps(body).encode("utf-8")

    for attempt in range(4):
        request = Request(
            f"{BASE_URL}{path}",
            data=payload,
            method="POST",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "Idempotency-Key": idempotency_key,
            },
        )
        try:
            with urlopen(request, timeout=30) as response:
                envelope = json.load(response)
        except HTTPError as error:
            if error.code != 429 or attempt == 3:
                raise RuntimeError(f"Infrai request returned HTTP {error.code}") from error
            retry_after = error.headers.get("Retry-After")
            delay = float(retry_after) if retry_after else 2 ** attempt
            time.sleep(delay)
            continue

        if not envelope.get("ok"):
            error = envelope.get("error") or {}
            raise RuntimeError(error.get("message") or str(error))
        return envelope.get("data") or {}

    raise RuntimeError("Rate limit retry window ended")


class _Cron:
    def create(self, *, cron_expr: str, task: str) -> dict:
        return _post(
            "/v1/cron/create",
            {"cron_expr": cron_expr, "task": task},
            idempotency_key=str(uuid.uuid4()),
        )


class _Infrai:
    cron = _Cron()


infrai = _Infrai()
