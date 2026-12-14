from copy import deepcopy

from eth_account.signers.local import LocalAccount

from genlayer_py.chains import localnet
from genlayer_py.types import GenLayerChain

from .genlayer_client import GenLayerClient


def create_client(
    chain: GenLayerChain = localnet,
    endpoint: str | None = None,
    account: LocalAccount | None = None,
) -> GenLayerClient:
    chain_config = deepcopy(chain or localnet)
    if endpoint is not None:
        preset_url = chain_config.rpc_urls["default"]["http"][0]
        if endpoint.rstrip("/") != preset_url.rstrip("/"):
            # A custom endpoint, such as your own node, never broadcasts elsewhere;
            # genlayer-js createClient drops the fallback the same way
            chain_config.broadcast_fallback_rpc_url = None
        chain_config.rpc_urls["default"]["http"] = [endpoint]
    client = GenLayerClient(chain_config, account)
    client.initialize_consensus_smart_contract()
    return client
