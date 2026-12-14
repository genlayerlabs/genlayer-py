from types import SimpleNamespace
from unittest.mock import patch

import pytest

from genlayer_py.chains.localnet import localnet
from genlayer_py.chains.studionet import studionet
from genlayer_py.chains.testnet_bradbury import testnet_bradbury
from genlayer_py.chains.testnet_clarke import testnet_clarke
from genlayer_py.client.client import GenLayerClient, create_client
from genlayer_py.exceptions import GenLayerError
from genlayer_py.provider import GenLayerProvider

NODE = "https://node.example/api"
CHAIN = "https://chain.example/"
METHOD_NOT_FOUND = {
    "error": {"code": -32601, "message": "method not found: eth_sendRawTransaction"}
}


def _replies(by_url):
    calls = []

    def post(url, json, headers):
        calls.append((url, json["method"]))
        return SimpleNamespace(json=lambda: by_url[url], text="")

    return calls, post


def test_broadcast_goes_to_the_fallback_when_the_node_lacks_the_method():
    calls, post = _replies({NODE: METHOD_NOT_FOUND, CHAIN: {"result": "0xabc"}})
    provider = GenLayerProvider(NODE, broadcast_fallback_url=CHAIN)

    with patch("genlayer_py.provider.provider.requests.post", side_effect=post):
        response = provider.make_request("eth_sendRawTransaction", ["0x02"])

    assert response.get("result") == "0xabc"
    assert calls == [
        (NODE, "eth_sendRawTransaction"),
        (CHAIN, "eth_sendRawTransaction"),
    ]


@pytest.mark.parametrize(
    "error",
    [
        {"code": "-32601", "message": "unavailable"},
        {"code": -32000, "message": "the method eth_sendRawTransaction does not exist"},
        {"code": -32000, "message": "Method not supported"},
    ],
)
def test_method_unavailable_is_recognised_by_code_or_message(error):
    calls, post = _replies({NODE: {"error": error}, CHAIN: {"result": "0xabc"}})
    provider = GenLayerProvider(NODE, broadcast_fallback_url=CHAIN)

    with patch("genlayer_py.provider.provider.requests.post", side_effect=post):
        response = provider.make_request("eth_sendRawTransaction", ["0x02"])
    assert response.get("result") == "0xabc"
    assert len(calls) == 2


def test_other_errors_and_other_methods_do_not_fall_back():
    rejected = {"error": {"code": -32000, "message": "nonce too low"}}
    calls, post = _replies({NODE: rejected, CHAIN: {"result": "0xabc"}})
    provider = GenLayerProvider(NODE, broadcast_fallback_url=CHAIN)

    with (
        patch("genlayer_py.provider.provider.requests.post", side_effect=post),
        pytest.raises(GenLayerError, match="nonce too low"),
    ):
        provider.make_request("eth_sendRawTransaction", ["0x02"])
    assert calls == [(NODE, "eth_sendRawTransaction")]

    calls, post = _replies({NODE: METHOD_NOT_FOUND, CHAIN: {"result": "0x1"}})
    with (
        patch("genlayer_py.provider.provider.requests.post", side_effect=post),
        pytest.raises(GenLayerError, match="method not found"),
    ):
        provider.make_request("eth_call", [{}])
    assert calls == [(NODE, "eth_call")]


def test_without_a_fallback_the_error_is_raised():
    calls, post = _replies({NODE: METHOD_NOT_FOUND})
    provider = GenLayerProvider(NODE)

    with (
        patch("genlayer_py.provider.provider.requests.post", side_effect=post),
        pytest.raises(GenLayerError, match="method not found"),
    ):
        provider.make_request("eth_sendRawTransaction", ["0x02"])
    assert calls == [(NODE, "eth_sendRawTransaction")]


def test_public_testnets_use_their_node_rpc_with_the_chain_rpc_as_fallback():
    assert testnet_clarke.rpc_urls == {
        "default": {"http": ["https://rpc.clarke.genlayer.com"]}
    }
    assert testnet_bradbury.rpc_urls == {
        "default": {"http": ["https://rpc.bradbury.genlayer.com"]}
    }
    for chain in (testnet_clarke, testnet_bradbury):
        assert (
            chain.broadcast_fallback_rpc_url == "https://rpc.testnet-chain.genlayer.com"
        )
    for chain in (localnet, studionet):
        assert chain.broadcast_fallback_rpc_url is None


def test_create_client_keeps_the_fallback_only_for_the_preset_endpoint():
    with patch.object(GenLayerClient, "initialize_consensus_smart_contract"):
        preset = create_client(chain=testnet_clarke)
        same = create_client(
            chain=testnet_clarke, endpoint="https://rpc.clarke.genlayer.com/"
        )
        custom = create_client(
            chain=testnet_clarke, endpoint="https://my-node.example/api"
        )

    assert (
        preset.provider.broadcast_fallback_url
        == "https://rpc.testnet-chain.genlayer.com"
    )
    assert (
        same.provider.broadcast_fallback_url == "https://rpc.testnet-chain.genlayer.com"
    )
    assert custom.provider.broadcast_fallback_url is None
    assert custom.provider.url == "https://my-node.example/api"
    assert testnet_clarke.broadcast_fallback_rpc_url is not None  # preset untouched
