import time
from typing import Any

import requests
from web3.providers import BaseProvider
from web3.types import RPCEndpoint, RPCResponse

from genlayer_py.exceptions import GenLayerError


def rpc_result(response: RPCResponse) -> Any:
    """Raises ``GenLayerError`` if a successful response carries no ``result``."""
    if "result" not in response:
        raise GenLayerError("RPC response has no result")
    return response["result"]


class GenLayerProvider(BaseProvider):
    """
    A Web3 provider implementation for interacting with GenLayer RPC endpoints, handling JSON-RPC requests and responses.
    """

    def __init__(self, url: str) -> None:
        self.url = url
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
        try:
            response = requests.post(
                self.url,
                json=payload,
                headers={
                    "Content-Type": "application/json",
                    "User-Agent": "genlayer-py",
                },
            )
        except requests.exceptions.RequestException as err:
            raise GenLayerError(f"Request to {self.url} failed: {err!s}") from err
        try:
            resp = response.json()
        except ValueError as err:
            response_preview = (
                response.text[:500]
                if len(response.text) <= 500
                else f"{response.text[:500]}..."
            )
            raise GenLayerError(
                f"{method} returned invalid JSON: {err}. Response content: {response_preview}"
            ) from err
        self._raise_on_error(resp, method)
        return resp

    def _raise_on_error(self, resp: dict[str, Any], ctx: str) -> None:
        if resp.get("error"):
            err = resp.get("error", {})
            raise GenLayerError(
                f"{ctx} failed (code={err.get('code', 'unknown')}): {err.get('message', 'unknown error')}"
            )
