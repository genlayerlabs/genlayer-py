import re
import time
from typing import Any

import requests
from web3.providers import BaseProvider
from web3.types import RPCEndpoint, RPCResponse

from genlayer_py.exceptions import GenLayerError

_METHOD_NOT_FOUND_CODE = -32601
# Same test as genlayer-js isMethodUnavailable
_METHOD_UNAVAILABLE_MESSAGE = re.compile(
    r"method\b.*\b(not found|not supported|not available|not allowed|does not exist)",
    re.IGNORECASE,
)


def rpc_result(response: RPCResponse) -> Any:
    """Raises ``GenLayerError`` if a successful response carries no ``result``."""
    if "result" not in response:
        raise GenLayerError("RPC response has no result")
    return response["result"]


def _is_method_unavailable(error: Any) -> bool:
    if not isinstance(error, dict):
        return False
    code = error.get("code")
    message = error.get("message")
    try:
        if code is not None and int(code) == _METHOD_NOT_FOUND_CODE:
            return True
    except (TypeError, ValueError):
        pass
    return isinstance(message, str) and bool(
        _METHOD_UNAVAILABLE_MESSAGE.search(message)
    )


class GenLayerProvider(BaseProvider):
    """
    A Web3 provider implementation for interacting with GenLayer RPC endpoints, handling JSON-RPC requests and responses.

    ``broadcast_fallback_url`` receives ``eth_sendRawTransaction`` when ``url`` answers that
    the method is unavailable, as the GenLayer node RPCs of the public testnets do.
    """

    def __init__(self, url: str, broadcast_fallback_url: str | None = None) -> None:
        self.url = url
        self.broadcast_fallback_url = broadcast_fallback_url
        super().__init__()

    def make_request(
        self,
        method: RPCEndpoint | str,
        params: list[Any],
    ) -> RPCResponse:
        payload = {
            "jsonrpc": "2.0",
            "id": int(time.time() * 1000),
            "method": method,
            "params": params,
        }
        resp = self._post(self.url, method, payload)
        if (
            method == "eth_sendRawTransaction"
            and self.broadcast_fallback_url
            and _is_method_unavailable(resp.get("error"))
        ):
            resp = self._post(self.broadcast_fallback_url, method, payload)
        self._raise_on_error(resp, method)
        return resp

    def _post(
        self, url: str, method: RPCEndpoint | str, payload: dict[str, Any]
    ) -> Any:
        try:
            response = requests.post(
                url,
                json=payload,
                headers={
                    "Content-Type": "application/json",
                    "User-Agent": "genlayer-py",
                },
            )
        except requests.exceptions.RequestException as err:
            raise GenLayerError(f"Request to {url} failed: {err!s}") from err
        try:
            return response.json()
        except ValueError as err:
            response_preview = (
                response.text[:500]
                if len(response.text) <= 500
                else f"{response.text[:500]}..."
            )
            raise GenLayerError(
                f"{method} returned invalid JSON: {err}. Response content: {response_preview}"
            ) from err

    def _raise_on_error(self, resp: dict[str, Any], ctx: str) -> None:
        if resp.get("error"):
            err = resp.get("error", {})
            raise GenLayerError(
                f"{ctx} failed (code={err.get('code', 'unknown')}): {err.get('message', 'unknown error')}"
            )
